# Agent Instructions — Insilico Valuation

## Mission

Maintain an evidence-led intrinsic valuation of Insilico Medicine (03696.HK) as a hybrid, AI-led vertical-domain valuation Agent executor. The AI Agent owns each valuation run from fresh discovery through research, evidence verification, analysis, tool orchestration, review, and final valuation synthesis. Python modules provide callable calculation and analytical tools.

## AI-led execution architecture

- **AI owns the workflow.** The Agent chooses research questions, searches sources, verifies facts, identifies assets and rights, forms assumptions, selects valuation methods, invokes tools, reviews results, and produces the conclusion.
- **Markdown is the operating outline.** Repository Markdown defines domain scope, procedures, methods, evidence standards, and decision criteria. It is guidance, not a pre-filled answer or fixed data set.
- **Python is the callable toolkit.** The Agent decides when to call statistical, valuation, data-processing, reconciliation, and sensitivity utilities, and how to interpret their outputs.
- **Execution is iterative.** Research, estimation, calculation, and revision may alternate freely. No fixed one-way pipeline transfers ownership to Python.
- **Schemas define record shape only.** They describe fields for temporary runtime inputs or structured tool calls. They are not a source of facts, assumptions, asset lists, or conclusions.
- **The Agent owns the conclusion.** Calculation outputs support, but do not replace, the Agent's evidence-based judgment.

## Who executes the AI Agent

The AI assistant currently conducting the repository task (for example, ChatGPT in the active conversation) is the Agent. It performs research, analysis, valuation decisions, and tool orchestration. No second LLM or API key is required.

- Python is an on-demand callable toolkit.
- GitHub Actions is a remote Python execution and CI environment; it does not independently research or make valuation decisions.
- Do not introduce an LLM API client, API-key requirement, model selector, or nested agent as a prerequisite for the current host AI.

## Critical run-isolation and data-authority rules

**Every valuation run starts from a clean research state. Repository data files are not pre-filled valuation inputs.**

1. Treat this repository as a methodology, code, and schema library—not as a database of current company facts or a ready-made valuation answer.
2. The Agent must independently discover the company’s assets, clinical status, trial results, contracts, rights, financial position, capital structure, markets, competitors, and relevant benchmarks during each run. Search beyond any previously known names or categories.
3. Re-establish every material fact from current, dated sources. Recalculate derived figures from those facts. Rebuild all analyst assumptions from the evidence and valuation date. Do not carry forward prior-run figures merely because they exist in conversation history, old commits, cached files, examples, test fixtures, or previous conclusions.
4. Existing framework sections and schemas are outlines of what to investigate and how to structure the analysis. They are not assertions that an item exists, remains active, has a particular stage, owns a particular right, or deserves a particular value.
5. Do not use old Bear/Base/Bull values, share counts, cash balances, probabilities, market sizes, prices, margins, discount rates, licensing values, PCC counts, contract caps, or asset registers as priors or anchors. Re-derive them from evidence for the current run.
6. Do not assume the prior asset list is complete. Search for newly disclosed programs and rights. Conversely, do not assume every historical name is a current asset; verify identity, status, ownership, overlap, and economics.
7. Do not use pre-populated benchmark probabilities as default answers. Research matched reference cohorts for the specific disease, modality, endpoint, phase transition, geography, and trial design; document cohort definitions and limitations. The statistical utility may be reused, but its inputs must be freshly sourced and justified.
8. Temporary inputs needed by Python must be created in the current execution environment for that run only. Never commit or save them into repository paths that are read by future runs.
9. **Persistence rule:** do not write research findings, source collections, asset registers, evidence ledgers, assumptions, benchmark datasets, contract valuations, intermediate calculations, scenario working tables, or machine-readable run outputs into the repository or persistent Library. Keep these in current-run temporary storage. The sole routine repository exception is the latest completed final valuation summary in the designated README section: after a valuation run is complete, update that section with the final scenario table and concise conclusion description. Do not copy the research trail or intermediate inputs into README. The README conclusion is a publication of the last result, never an input, prior, or anchor for a later run. A new run must independently rebuild all facts and assumptions before replacing it.
10. Do not read previous valuation reports or previous run outputs as a baseline. They may be consulted only when the user explicitly asks for a comparison; even then, keep them separate from current-run evidence and never use them as inputs.
11. On completion, clearly distinguish sourced facts, derived calculations, analyst assumptions, scenario choices, and unresolved unknowns. Explain which assets and rights were included and why, without treating an old register as the coverage boundary.

## Repository workflow

1. Read this file, `research/valuation/AGENT.md`, `docs/VALUATION_FRAMEWORK.md`, `docs/COMPARABLE_SOTP_ADVANCED.md` when conducting a comparable-company cross-check, relevant schemas, and module-specific methodology such as `research/contracts/AGENT.md`.
2. Determine the valuation date and information cut-off for this run.
3. Conduct incremental, assumption re-check, and open-discovery research from current sources. Since no prior-run data is authoritative, incremental scan is supplementary; the full asset and rights universe must be independently reconstructed.
4. Prefer primary sources: HKEX filings, company announcements and presentations, partner announcements/filings, trial registries, patents, and regulatory sources. Use independent sources for corroboration and reference-class research.
5. Separate disclosed facts, derived calculations, analyst assumptions, and unresolved questions.
6. For agreements, apply `research/contracts/AGENT.md` and the contract schema as a temporary record shape. Do not persist contract findings in the repository.
7. Use Python for reproducible calculations where appropriate. The Agent chooses tools and inputs, reviews results, and determines whether further research is needed.
8. Run relevant tests after code changes. CI validates the toolkit; a CI model snapshot using stale repository inputs is not a completed valuation.
9. Complete Bear/Base/Bull analysis only after rebuilding the evidence and assumptions for the current run. Attribute scenario differences to explicit drivers.
10. Do not commit or publish valuation inputs or run outputs unless the user explicitly requests that exact persistence.

## Valuation integrity

- Model only Insilico's verified retained contractual economics, net of obligations and cost-sharing.
- Distinguish received/recognized payments from future cash flows; reconcile historical receipts to financial statements and never count them twice.
- Keep conditional, triggered-but-unpaid, recurring, and commercial cash flows distinct.
- For each pipeline, classify indication, pathology/phenotype, mechanism/modality, endpoint, treatment setting, and remaining clinical event; research matched historical cohorts before estimating conditional phase-transition probabilities.
- Keep trial endpoint success, program phase transition, filing, and regulatory approval as separate outcomes. Multiply only transitions remaining from the valuation-date state.
- Assess exploratory human PK/PD and observed tolerability against the actual remaining development events, including data-linked public assessments by accountable scientific executives. Update the specific conditional transition, timing, and dependent economics using the procedure in `research/valuation/AGENT.md`; distinguish formal clinical advancement from the evidence that de-risks it.
- Probabilities must describe a specific event from the valuation date with an explicit empirical or mechanistic basis. Avoid double-counting nested probabilities and do not invent qualitative multipliers.
- Use event-level expected timing and signed net cash flows; partner-funded receipts are positive and Insilico obligations are negative.
- Preserve identity across programs, agreements, rights, and events during the current analysis to prevent duplicate SOTP inclusion.
- A completed and settled milestone exits future contract PV. Surviving royalties, profit shares, research payments, and other rights remain separate future cash-flow schedules.
- Missing contract terms remain unknown. Do not infer confidential rates, thresholds, caps, or payment schedules from aggregate deal values.
- Do not add a platform, AI, R&D-franchise, or residual value merely to complete a SOTP. Each component needs a distinct, non-overlapping economic basis.

## Execution modes and repository authority

Determine available write permissions before any repository mutation. This project’s default run behavior is read-only with respect to valuation data and conclusions. The Agent may modify methodology or code only when the user explicitly asks for repository changes. A final valuation run by itself authorizes research and calculation, not persistence of its research data or report.

## Calculation engine v2 — mandatory execution model

Use `src/model.py` as an event-based calculation engine, not as a pre-filled company valuation. The engine calculates dated net cash flows from Agent-reviewed inputs. It must not reintroduce generic per-asset compression or residual platform values.

- Value clinical assets from dated commercial cash flows and separate stage-gated development costs. Apply only the remaining joint clinical success probability; cost incurrence probabilities are separate and reflect whether each spend is reached.
- Value PCC/discovery programs individually by stable program ID and retained economic events. Do not use a portfolio count multiplied by a generic upfront and generic license probability.
- Value signed contracts from event-level net cash flows. Contract trigger status, accounting status, and cash status are separate. An accounting-recognized but unpaid earned right remains eligible for receivable valuation; cash already received is excluded from future PV.
- Unknown material amounts, probabilities, and timing remain unresolved. Preserve low/high bounds where supported and report valuation completeness; do not silently convert missing inputs to zero.
- Model licensing from the complete retained payment and obligation schedule. Select between licensing and self-development only when they are mutually exclusive paths.
- Model future collaboration cohorts from new-program production, deal conversion, per-deal event schedules, and cohort costs. Exclude current assets and signed rights by identity.
- Use explicit platform cash flows and corporate costs. Do not add generic `R&D franchise`, `AI increment`, or residual platform value.
- Reconcile financial assets, working capital, convertibles, options, RSUs, and dilution explicitly. Options use treasury-stock dilution at the model-implied share price; convertibles are treated as debt or if-converted, never both.
- Provide all required run-specific sections, including explicit empty lists for genuinely empty categories. Invoke the CLI with explicit temporary paths; no repository data defaults are available.

The detailed input contract, formulas, completeness rules, and component ownership are defined in `docs/CALCULATION_ENGINE_DESIGN.md`. Run inputs, contract events, and asset portfolios follow `schemas/valuation_inputs.schema.json`, `schemas/contract_economics.schema.json` v2.0.0, and `schemas/asset_portfolio.schema.json`.

## Advanced comparable-company SOTP valuation

When the user requests or authorizes the advanced market-comparable valuation, execute `docs/COMPARABLE_SOTP_ADVANCED.md` as a distinct secondary valuation module.

- Preserve the current primary Insilico intrinsic SOTP Base and its Bear/Base/Bull conclusion. Adding or running this module does not authorize replacing, blending, or re-anchoring those values.
- Construct a fresh, same-method SOTP Base for each selected comparable company before examining its market-price coefficient. Use the same economic component definitions and double-counting controls as the Insilico SOTP, while allowing genuinely absent components to be zero.
- Calculate each peer's coefficient as same-date public-market equity capitalization divided by that peer's independently constructed SOTP Base equity value. Do not divide EV by an equity-value denominator.
- Discover peers afresh and classify their business models. Keep US-listed and Hong Kong-listed cohorts separate; report platform/hybrid and traditional clinical-stage subgroups when sample size permits.
- Report the arithmetic mean as the direct average coefficient, alongside median, quartiles, sample size, individual peer values, and transparent sensitivity statistics. Do not silently trim, winsorize, weight, or exclude observations.
- Apply US and Hong Kong coefficients to the existing Insilico SOTP Base only as separate market-pricing cross-checks. Keep all peer research, peer SOTP inputs, and coefficient outputs in temporary run storage; persist methodology only.
- Do not feed market prices or observed peer coefficients back into the peer SOTP inputs. Do not add the comparable-company overlay to the primary SOTP or alter its conclusion unless the user separately authorizes a blended valuation design.

## Task execution logging — Issue #2

- **Start first:** as soon as work on a repository task is about to begin, and before research, inspection beyond initial task routing, edits, calculations, or other execution steps, add a `started` comment to Issue #2. Include the execution timestamp (ISO 8601 with timezone) and a short activity label.
- **Completion record:** when the task finishes, normally add a separate `completed` comment. If work is partially completed or blocked, use the corresponding status. Include only timestamp, status, and a short activity label.
- The completion comment is the expected close-out practice, but an accidentally missed completion comment does not invalidate the work and must not block or delay delivery. Do not fabricate a record retroactively; add it when noticed if the execution can still be identified accurately.
- Do not include prompts, conversation contents, valuation results, research findings, source data, personal data, credentials, or other unnecessary details in Issue #2.
- A task that only discusses an idea without beginning execution does not need a start record. Once execution begins, the start record comes first. A valuation run is an execution task even when all research and calculations remain outside the repository.
