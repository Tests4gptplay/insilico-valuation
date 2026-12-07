# Agent Instructions — Insilico Valuation

## Mission

Maintain an evidence-led intrinsic valuation model for Insilico Medicine (03696.HK) as a hybrid, AI-led vertical-domain valuation Agent executor. The AI Agent owns the complete valuation run, from discovery and research through analysis, tool orchestration, result review, and final valuation synthesis. Python modules provide callable tools for deterministic calculations, statistical methods, data transformations, diagnostics, and reproducible reconciliations; they support the Agent's execution and do not independently own or advance the valuation workflow.

## AI-led execution architecture

This repository is designed for an AI Agent to execute the valuation work end to end.

- **AI owns the workflow.** The Agent interprets the task, chooses the research questions and sequence, discovers and verifies evidence, classifies assets and events, forms and revises assumptions, selects valuation methods, decides which tools to call, checks the returned results, and produces the integrated valuation and report.
- **Markdown guides the Agent.** Repository instructions and the valuation framework provide domain knowledge, research procedures, decision criteria, valuation methods, and completion expectations. They are instructions for the AI Agent, not a program specification that must be passed to Python.
- **Python is the callable toolkit and execution harness.** Python modules and scripts expose reusable calculation, statistical, data-processing, diagnostic, and validation capabilities for the AI Agent. The Agent decides when to call them, which operations and inputs are appropriate, how to combine their results, and whether another research or calculation pass is needed.
- **Execution is iterative.** Research, estimation, calculation, diagnostics, and revision may alternate in any order that serves the task. The Agent may call the same utility repeatedly as evidence or assumptions change. No fixed one-way Python pipeline owns the run.
- **Schemas define local data contracts.** A schema may describe a particular tool's inputs/outputs or a persistent research record. It does not define the Agent's reasoning boundary or require all research to be completed and serialized before the Agent can continue.
- **The Agent owns the conclusion.** Python returns calculation results; the AI Agent evaluates their meaning, checks consistency against the evidence and valuation logic, explains uncertainty, and integrates them into the final result.

## Who executes the AI Agent

The AI Agent in this project is the AI assistant currently conducting the repository task (for example, ChatGPT in the active conversation). It reads and follows these repository instructions, performs web research, evaluates evidence, makes valuation decisions, and decides which repository tools and Python utilities to use. The repository does not require a second AI model or a separately deployed LLM process to act as the Agent.

- The current host AI is the reasoning and research executor. Its available repository, web, and tool integrations determine how it reads files, searches sources, and invokes calculations.
- Python is a callable toolkit. The host AI chooses and invokes the relevant Python functions or scripts, inspects their outputs, and decides the next step.
- GitHub Actions is a remote Python execution and CI environment. It can install the project dependencies, run tests, execute deterministic model calculations, and return artifacts/logs to the host AI. It does not become the AI Agent and does not independently conduct research or make valuation decisions.
- A workflow run that only passes tests or runs the valuation calculator is a Python/CI execution, not a completed AI-led valuation run.
- Do not introduce an LLM API client, API key requirement, model selection setting, or nested AI-agent invocation as a prerequisite for the host AI to perform the valuation. Only add such an integration if the user explicitly requests a separately autonomous model service.
- When the host AI cannot directly execute Python in its current environment, it may use an available remote execution mechanism such as GitHub Actions, then retrieve and inspect the outputs. The AI remains responsible for interpreting those outputs and continuing the research.

## Repository workflow

1. Read this file, `research/valuation/AGENT.md`, `docs/VALUATION_FRAMEWORK.md`, the current valuation report, relevant assumptions, `data/assets.json`, and `data/evidence_ledger.json` before changing model inputs.
2. Identify the exact research question and the valuation module it affects.
3. Search primary sources first: HKEX filings, company announcements and presentations, partner announcements/filings, trial registries, patents and regulatory sources. Use secondary sources to add context and cross-check.
4. Record source URLs, publication dates, access dates, the exact fact supported, and the evidence class. Add material sources to `data/evidence_ledger.json` using the existing conventions.
5. Separate disclosed facts, derived calculations, analyst assumptions, and unresolved questions. Never convert a headline deal cap into present value.
6. For partnered agreements, follow `research/contracts/AGENT.md`. Produce structured findings conforming to `schemas/contract_economics.schema.json`.
7. Research outputs begin as `review_status: "draft"`. The AI Agent performs the source, event, arithmetic, and de-duplication review; once those checks pass, it changes the relevant agreement to `review_status: "reviewed"`. This is an evidence-review state, not a separate manual approval queue. When the Agent invokes the contract calculation utility, that utility uses reviewed agreements as calculation inputs.
8. Use the Python toolkit for arithmetic, statistical procedures, cash-flow discounting, aggregation, and other operations where deterministic and reproducible calculations are appropriate. The AI Agent remains responsible for choosing the method and inputs, evaluating the outputs, and integrating the results into its valuation reasoning.
9. The AI Agent decides when to invoke the Python utilities, the calculation entry point, and relevant tests. A full model invocation is one available tool call within the Agent-led run, not the owner or orchestrator of the research workflow. After code or formal valuation-input changes, run the relevant calculation and test commands and record the exact commands and observed results.
10. When evidence and the applicable quantitative method meet the accepted standards in `research/valuation/AGENT.md`, update the formal model inputs automatically, preserve old/new values and provenance, regenerate Bear/Base/Bull valuation outputs, and record the valuation attribution. Retain the existing input when evidence conflicts, material terms are missing, or no defensible quantitative mapping exists; continue other supported work.
11. Update documentation when the implemented behavior or data contract changes.

## Valuation integrity

- Use the valuation date and currency conventions in the current assumptions.
- Model only Insilico's retained contractual economics, net of obligations and cost-sharing.
- Distinguish received/recognized payments from future cash flows; reconcile historical receipts to financial statements and never count them twice.
- Keep conditional, triggered-but-unpaid, recurring, and commercial cash flows distinct.
- For each pipeline, first classify the exact indication, pathology/phenotype, mechanism/modality, endpoint, treatment setting, and remaining clinical event; then actively research matched historical reference cohorts before estimating conditional phase-transition probabilities. Refine the selected cohort by endpoint observability, trial design, and other supported predictors, with hierarchical pooling when samples are sparse. Maintain separate outcomes for trial endpoint success, program phase transition, filing, and regulatory approval. Multiply only transitions remaining from the valuation-date state. Update priors from project-specific evidence through reproducible predictive/Bayesian methods; do not invent qualitative adjustment factors or hand-scored observability multipliers. Trial geography and regulatory designations are modeled as distinct pathway attributes.
- Probabilities must describe the chance of the specific event occurring from the valuation date, with an explicit basis. Avoid multiplying nested probabilities twice.
- Use event-level expected timing and signed net cash flows; partner-funded receipts are positive and Insilico obligations are negative.
- Preserve Program ID, Agreement ID, Right ID, and Event ID across the lifecycle. PCC programs move out of the PCC valuation pool when human clinical development begins; continuing program tracking does not create duplicate value.
- A completed and settled milestone exits future contract PV. Any surviving royalty, profit share, research payment, or other right remains as a separate future cash-flow schedule; if no economics survive, close the right. Reconcile receipts to financial assets and do not count the same cash flow twice.
- Preserve agreement-level and asset-level identity to prevent duplicate SOTP inclusion.
- Missing contract terms remain explicit unknowns. Do not infer confidential rates, thresholds, caps, or payment schedules from aggregate deal values.
- Do not overwrite existing assumptions merely to make the model produce a larger or smaller result.

## Change scope

Make the smallest change that implements the requested research or model improvement. Preserve existing model behavior unless the task explicitly changes it. Do not introduce unrelated dependencies, generated artifacts, monitoring jobs, or release changes.

## Execution modes and repository authority

The research, evidence, quantification, and valuation standards are identical for every execution mode. Repository permissions determine where results are delivered and whether upstream files can be changed.

### Maintainer / upstream write access

When the executing agent has explicit write authorization to the original repository:
- It may update formal model inputs, reviewed contract findings, evidence records, reports, and implementation files within the task scope.
- Before changing formal inputs, complete evidence verification and quantify the parameter impact. Preserve the previous values and provenance in the repository's established history/ledger conventions.
- Run the valuation and relevant tests after changes, inspect the resulting valuation deltas, and commit/push only within the granted authorization.
- Record substantive execution in Issue #2 after the work.

### Non-maintainer / no upstream write access

When the executing agent can research and run the project but does not have write permission to the original repository:
- Complete the requested research, evidence verification, quantitative analysis, and valuation calculation using the repository's current model and data as the baseline.
- Present the resulting findings, updated parameter values (where evidence supports them), Bear/Base/Bull valuation results, valuation deltas, source references, unresolved items, and calculation/test status directly in the conversation.
- Do not attempt to push, commit, open a pull request, or modify the original repository's formal inputs, reports, or research records. No result submission to the repository is required.
- Local working-copy changes or temporary calculation files may be used when needed to run and verify the analysis; treat them as execution artifacts and deliver the substantive result in the conversation.
- Add the minimal execution check-in to Issue #2 if commenting is available. The check-in is the only repository-side record required for this mode; it does not need to contain the research result or any sensitive details.
- If Issue #2 cannot be commented on, state that the check-in could not be posted and provide the execution date/time and status in the conversation.

### Choosing the mode

Determine the available upstream permissions at the start of execution. Do not infer write access from the ability to read or clone the repository. If permission is absent or a write is rejected, continue in the non-maintainer mode rather than repeatedly attempting upstream writes. A user who explicitly authorizes a different delivery path may override this default for that task.

## AI execution check-in

After an AI agent performs substantive work involving this repository (such as research, editing repository files, running the valuation model, or executing validation/tests), it must add a check-in comment to [the Agent execution check-in issue](https://github.com/Tests4gptplay/insilico-valuation/issues/2).

Each check-in should contain only:
- Execution date and time with timezone, preferably ISO 8601.
- Execution status: `completed`, `partially completed`, or `blocked`.
- Optionally, a brief non-sensitive activity label.

The GitHub comment timestamp serves as an additional server-side record. Keep the comment minimal: do not include prompts, conversation contents, personal data, credentials, tokens, private source material, confidential information, or unnecessary execution details. Date/time and status are sufficient.

Do not add check-ins for merely reading public repository files or discussing the project without performing repository work. For a substantive execution, add the check-in after the work so the recorded status reflects the actual outcome. If work is partially completed or blocked, state that accurately.

