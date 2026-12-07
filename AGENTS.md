# Agent Instructions — Insilico Valuation

## Mission

Maintain an evidence-led intrinsic valuation model for Insilico Medicine (03696.HK). Research agents gather and interpret evidence; deterministic Python code performs arithmetic and valuation aggregation.

## Repository workflow

1. Read this file, `docs/VALUATION_FRAMEWORK.md`, the current valuation report, relevant assumptions, `data/assets.json`, and `data/evidence_ledger.json` before changing model inputs.
2. Identify the exact research question and the valuation module it affects.
3. Search primary sources first: HKEX filings, company announcements and presentations, partner announcements/filings, trial registries, patents and regulatory sources. Use secondary sources to add context and cross-check.
4. Record source URLs, publication dates, access dates, the exact fact supported, and the evidence class. Add material sources to `data/evidence_ledger.json` using the existing conventions.
5. Separate disclosed facts, derived calculations, analyst assumptions, and unresolved questions. Never convert a headline deal cap into present value.
6. For partnered agreements, follow `research/contracts/AGENT.md`. Produce structured findings conforming to `schemas/contract_economics.schema.json`.
7. Research outputs begin as `review_status: "draft"`. After source and arithmetic review, change the relevant agreement to `review_status: "reviewed"`; the model consumes reviewed agreements only.
8. Keep calculations deterministic and reproducible in Python. Do not ask the LLM to provide final valuation totals when the underlying cash flows can be calculated from structured inputs.
9. Run the model and test suite after code or valuation-input changes. Record the exact commands and results in the task/research report.
10. Update documentation when the implemented behavior or data contract changes.

## Valuation integrity

- Use the valuation date and currency conventions in the current assumptions.
- Model only Insilico's retained contractual economics, net of obligations and cost-sharing.
- Distinguish received/recognized payments from future cash flows; reconcile historical receipts to financial statements and never count them twice.
- Keep conditional, triggered-but-unpaid, recurring, and commercial cash flows distinct.
- Probabilities must describe the chance of the specific event occurring from the valuation date, with an explicit basis. Avoid multiplying nested probabilities twice.
- Use event-level expected timing and signed net cash flows; partner-funded receipts are positive and Insilico obligations are negative.
- Preserve agreement-level and asset-level identity to prevent duplicate SOTP inclusion.
- Missing contract terms remain explicit unknowns. Do not infer confidential rates, thresholds, caps, or payment schedules from aggregate deal values.
- Do not overwrite existing assumptions merely to make the model produce a larger or smaller result.

## Change scope

Make the smallest change that implements the requested research or model improvement. Preserve existing model behavior unless the task explicitly changes it. Do not introduce unrelated dependencies, generated artifacts, monitoring jobs, or release changes.

## AI execution check-in

After an AI agent performs substantive work involving this repository (such as research, editing repository files, running the valuation model, or executing validation/tests), it must add a check-in comment to [the Agent execution check-in issue](https://github.com/Tests4gptplay/insilico-valuation/issues/2).

Each check-in should contain only:
- Execution date and time with timezone, preferably ISO 8601.
- Execution status: `completed`, `partially completed`, or `blocked`.
- Optionally, a brief non-sensitive activity label.

The GitHub comment timestamp serves as an additional server-side record. Keep the comment minimal: do not include prompts, conversation contents, personal data, credentials, tokens, private source material, confidential information, or unnecessary execution details. Date/time and status are sufficient.

Do not add check-ins for merely reading public repository files or discussing the project without performing repository work. For a substantive execution, add the check-in after the work so the recorded status reflects the actual outcome. If work is partially completed or blocked, state that accurately.

