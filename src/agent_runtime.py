from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUN_DIR = ROOT / "reports" / "agent_run"
MODEL = os.environ.get("OPENAI_MODEL", "gpt-6.2-astra")


def read_repo_file(path: str) -> dict:
    candidate = (ROOT / path).resolve()
    if ROOT not in candidate.parents and candidate != ROOT:
        raise ValueError("Path must remain inside the repository")
    if not candidate.is_file():
        raise FileNotFoundError(path)
    if candidate.stat().st_size > 200_000:
        raise ValueError("File exceeds the 200 KB tool-read limit")
    return {"path": path, "content": candidate.read_text(encoding="utf-8")}


def run_valuation_model() -> dict:
    output = RUN_DIR / "model_snapshot.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(
        [sys.executable, "src/model.py", "--out", str(output.relative_to(ROOT))],
        cwd=ROOT, text=True, capture_output=True
    )
    result = {"returncode": proc.returncode, "stdout": proc.stdout, "stderr": proc.stderr}
    if proc.returncode == 0:
        result["valuation"] = json.loads(output.read_text(encoding="utf-8"))
    return result


def run_tests() -> dict:
    proc = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
        cwd=ROOT, text=True, capture_output=True
    )
    return {"returncode": proc.returncode, "stdout": proc.stdout, "stderr": proc.stderr}


def list_repo_files() -> dict:
    ignored = {".git", ".venv", "__pycache__"}
    files = sorted(
        str(p.relative_to(ROOT)) for p in ROOT.rglob("*")
        if p.is_file() and not any(part in ignored for part in p.parts)
    )
    return {"files": files}


TOOLS = [
    {"type": "web_search"},
    {"type": "function", "name": "read_repo_file",
     "description": "Read a text file from the checked-out repository.",
     "parameters": {"type": "object", "properties": {"path": {"type": "string"}},
                    "required": ["path"], "additionalProperties": False},
     "strict": True},
    {"type": "function", "name": "list_repo_files",
     "description": "List files currently present in the repository workspace.",
     "parameters": {"type": "object", "properties": {}, "additionalProperties": False},
     "strict": True},
    {"type": "function", "name": "run_valuation_model",
     "description": "Run the deterministic valuation calculator and return its complete JSON output.",
     "parameters": {"type": "object", "properties": {}, "additionalProperties": False},
     "strict": True},
    {"type": "function", "name": "run_tests",
     "description": "Run the repository's Python unittest suite and return exact output.",
     "parameters": {"type": "object", "properties": {}, "additionalProperties": False},
     "strict": True},
]


def dispatch_tool(name: str, arguments: str) -> dict:
    args = json.loads(arguments or "{}")
    if name == "read_repo_file":
        return read_repo_file(args["path"])
    if name == "list_repo_files":
        return list_repo_files()
    if name == "run_valuation_model":
        return run_valuation_model()
    if name == "run_tests":
        return run_tests()
    raise ValueError(f"Unknown tool: {name}")


def load_agent_context() -> str:
    required = [
        "AGENTS.md",
        "research/valuation/AGENT.md",
        "docs/VALUATION_FRAMEWORK.md",
        "research/contracts/AGENT.md",
        "assumptions/base.json",
        "data/assets.json",
        "data/evidence_ledger.json",
        "research/contracts/findings/portfolio.json",
        "reports/latest.json",
    ]
    sections = []
    for rel in required:
        p = ROOT / rel
        if p.exists():
            sections.append(f"\\n\\n===== {rel} =====\\n" + p.read_text(encoding="utf-8"))
        else:
            sections.append(f"\\n\\n===== {rel} =====\\n[FILE MISSING]")
    return "".join(sections)


def main() -> int:
    parser = argparse.ArgumentParser(description="AI-led Insilico valuation Agent runtime")
    parser.add_argument("--request", default="Perform a fresh, evidence-led valuation refresh from the repository baseline.")
    args = parser.parse_args()

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("BLOCKED: OPENAI_API_KEY is not configured in GitHub Actions secrets.", file=sys.stderr)
        return 2

    try:
        from openai import OpenAI
    except ImportError:
        print("BLOCKED: install the 'openai' dependency before starting the Agent.", file=sys.stderr)
        return 2

    RUN_DIR.mkdir(parents=True, exist_ok=True)
    started = datetime.now(timezone.utc)
    instructions = """You are the AI-led valuation Agent for Insilico Medicine (03696.HK).
You own the complete research and valuation workflow. Markdown files are your domain instructions;
they are not inputs to Python. Python is a callable toolkit only. Choose your own research sequence,
use web_search for current primary sources first, verify dates and facts, and call Python tools when
useful. Research and calculation may alternate. Do not treat the existing asset register as the
boundary of discovery. Do not invent facts, contract terms, probabilities, or asset values.
Distinguish disclosed facts, derived calculations, analyst assumptions, and unresolved questions.
Follow the execution mode in AGENTS.md. This Actions run has contents:read permission and therefore
operates in non-maintainer mode: do not commit, push, or edit formal repository records. Present any
supported proposed input changes as precise diffs with source evidence and valuation impact. Save
the run report and calculation snapshot as workflow artifacts.
Run the existing tests and valuation calculator, inspect their exact outputs, and explain any
discrepancy. Finish with a Chinese report covering: execution summary, new discoveries, assumption
rechecks, clinical pipeline, partner economics, valuation result and changes, evidence URLs and
publication dates, unresolved questions, and exact tool/test results. Never fabricate a tool result."""
    context = load_agent_context()
    user_input = (
        f"Run started at {started.isoformat()} UTC.\n"
        f"User task: {args.request}\n\n"
        "Repository baseline context follows. Read additional files or search the web as needed.\n"
        + context
    )

    client = OpenAI(api_key=api_key, base_url=os.environ.get("OPENAI_BASE_URL") or None)
    response = client.responses.create(
        model=os.environ.get("OPENAI_MODEL", MODEL),
        instructions=instructions,
        input=user_input,
        tools=TOOLS,
        max_output_tokens=12000,
    )
    rounds = 0
    while True:
        calls = [item for item in response.output if getattr(item, "type", None) == "function_call"]
        if not calls:
            break
        rounds += 1
        outputs = []
        for call in calls:
            try:
                result = dispatch_tool(call.name, call.arguments)
                output = json.dumps(result, ensure_ascii=False, default=str)
            except Exception as exc:
                output = json.dumps({"error": type(exc).__name__, "message": str(exc)}, ensure_ascii=False)
            outputs.append({"type": "function_call_output", "call_id": call.call_id, "output": output})
        response = client.responses.create(
            model=os.environ.get("OPENAI_MODEL", MODEL),
            previous_response_id=response.id,
            instructions=instructions,
            input=outputs,
            tools=TOOLS,
            max_output_tokens=12000,
        )

    report = getattr(response, "output_text", "") or ""
    if not report.strip():
        report = json.dumps(response.model_dump(), ensure_ascii=False, indent=2)
    finished = datetime.now(timezone.utc)
    header = (
        "# AI Valuation Agent Run\n\n"
        f"- Started: {started.isoformat()}\n"
        f"- Finished: {finished.isoformat()}\n"
        f"- Model: {os.environ.get('OPENAI_MODEL', MODEL)}\n"
        f"- Tool rounds: {rounds}\n"
        f"- Git commit: {os.environ.get('GITHUB_SHA', 'local')}\n\n"
    )
    target = RUN_DIR / "final_report.md"
    target.write_text(header + report + "\n", encoding="utf-8")
    print(header + report)
    print(f"Report saved to {target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
