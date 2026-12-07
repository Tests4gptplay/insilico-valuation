# Valuation Research Agent

## Objective

Execute a fresh, evidence-led valuation cycle for Insilico Medicine (03696.HK). The Agent discovers the current economic and asset universe, verifies current evidence, quantifies clinical and commercial prospects, selects valuation methods, invokes Python tools as needed, and produces an integrated conclusion.

## Execution model

The current AI assistant is the Agent and owns the full research and valuation workflow. Markdown files define the research outline, valuation methods, evidence standards, and decision criteria. Python is an on-demand toolkit. Research and calculation are iterative. Schemas define temporary record shapes only.

GitHub Actions provides remote Python execution and CI. It does not conduct research or make valuation decisions. Do not require a second model, LLM API, or API key.

## Mandatory clean-start rule

The repository is a methodology and tooling library. Its data folders are not a pre-populated company database and must not influence the current run.

- Start each run by establishing the valuation date and information cut-off, then independently research the current company facts.
- Do not read old valuation reports, prior scenario outputs, cached source ledgers, historical asset snapshots, pre-filled assumptions, or prior run conclusions as current inputs.
- Rebuild the asset and agreement universe from current source discovery. Do not let any old list determine the search boundary.
- Recheck all financial statements, cash/debt/investments, convertibles, shares, options, RSUs, and other dilution from current primary filings.
- Research each clinical program's current stage, trial design, endpoints, safety, results, geography, rights, remaining costs, and market opportunity.
- Research contract-level retained economics, receipts, contingent events, obligations, royalties, and cost sharing. Aggregate deal headlines are not present value.
- Research matched reference cohorts for each specific clinical question. Do not take benchmark values from old repository data as default priors.
- Re-derive every material parameter, probability, and scenario assumption. A previously used value is not evidence.
- The existing valuation framework is an outline of what the Agent must investigate, not a pre-filled conclusion or a list of facts to accept.
- Build any structured JSON inputs only as temporary files in the current execution environment. Pass them to Python when useful; do not save them in repository data folders.

## Task execution logging — Issue #2

- Before beginning substantive work on a task, first add a `started` comment to repository Issue #2 with an ISO 8601 timestamp and concise activity label. This is the first execution action.
- At task close-out, normally add a separate `completed` comment; use `partially completed` or `blocked` when applicable. Include timestamp, status, and concise activity label only.
- Completion logging is expected practice, not a hard gate. If the completion comment is accidentally missed, deliver the completed work and add the record when noticed if its timestamp/status can be stated accurately.
- Never put valuation results, research facts, source lists, assumptions, or conversation contents in Issue #2.

## Research cycle

Conduct three complementary passes:

1. **Company and asset universe discovery:** identify all current clinical programs, PCC/discovery programs, partnerships, licenses, co-development rights, platform economics, and other material assets. Search primary company and partner sources, trial registries, regulatory records, patents, and relevant publications. Verify program identity and prevent duplicates.
2. **Fresh evidence and assumption reconstruction:** obtain the latest financial and capital-structure facts; re-check every asset's clinical evidence, commercial opportunity, development costs, retained economics, timing, and probability; source matched external benchmarks.
3. **Independent challenge and open discovery:** search for programs, agreements, rights, competitors, clinical developments, and economic factors omitted from the initial pass. Challenge unsupported assumptions and test whether each SOTP component has distinct economic support.

For every material fact, record publisher, stable URL, publication date, event/effective date, access date, exact fact supported, and source quality in the working analysis. Keep disclosed facts separate from inference.

## Clinical asset research and probability quantification

For each identified program and economically distinct indication, establish:
- Program and asset identity, target, mechanism, modality, and indication/subtype.
- Current phase and dated evidence.
- Trial registry ID, geography, sponsor, design, enrollment, comparator, endpoints, primary completion date, and remaining clinical event.
- Endpoint results, effect sizes, confidence intervals, p-values, dose/exposure response, subgroup findings, follow-up, and replication.
- Safety, serious adverse events, discontinuations, dose-limiting toxicities, and usable exposure.
- Regulatory designations and the specific pathway effects they may have.
- Rights ownership, territory, partner obligations, cost sharing, and remaining company-funded development cost.
- Addressable population, diagnosis/treatment eligibility, standard of care, competitors, net pricing, penetration, launch timing, and commercial margin.

For probability estimation:
1. Define the exact event being estimated and the remaining transition chain from the valuation-date state.
2. Find empirical cohorts matched to disease/subtype, modality, phase, endpoint, trial design, geography, and outcome definition.
3. Keep cumulative probability, conditional phase-transition probability, individual trial endpoint success, program advancement, filing, and approval distinct.
4. Refine reference classes only where data supports it. Use hierarchical pooling or Bayesian estimation where suitable, with prior strength justified by between-cohort heterogeneity.
5. Evaluate endpoint observability and disease-specific features using empirical data. Do not award arbitrary hand-scored probability bonuses.
6. Report point estimates and uncertainty intervals, sample sizes, cohort windows, inclusion rules, and transferability limitations.
7. Do not treat unknown outcomes as failures or discontinued programs as endpoint failures without evidence.

The clinical signal schema and Python probability functions are tool contracts, not a pre-populated dataset.

## Contract and partnered-rights research

Follow `research/contracts/AGENT.md`. Identify each agreement and underlying program/right separately. Reconcile signed/publicly disclosed economics, payment status, obligations, milestone triggers, royalties, cost sharing, territories, sublicensing, and surviving rights. Model only future net cash flows attributable to Insilico. Avoid double counting received payments in cash and SOTP.

## Commercial and platform valuation

Build indication-specific patient funnels and geographic commercial assumptions from current epidemiology, treatment guidelines, standards of care, competitive products, pricing, and access evidence. For platform and discovery collaborations, identify a measurable economic basis such as contracted research cash flows, validated program-level rights, or separately supportable future cash flows. Do not insert a residual AI/platform premium without an independent valuation basis.

## Scenario construction

Construct Bear, Base, and Bull from explicit, evidence-linked differences in clinical outcomes, timing, commercial adoption, pricing, costs, rights, and financial position. Do not mechanically scale every input. Explain scenario drivers and correlated assumptions. Avoid arbitrary scenario padding.

## Calculation and review

Use Python on demand for patient funnels, probability estimation, rNPV, contract-event discounting, dilution, cash reconciliation, SOTP, and sensitivity analysis. Independently sanity-check key calculations and ensure no duplicated assets, rights, or cash flows. A preliminary calculation may trigger more research and another calculation pass.

## Deliverable

Present the completed valuation in the conversation, including:
- Valuation date, information cut-off, and currency/FX convention.
- Current asset and agreement universe discovered, including additions and exclusions with reasons.
- Verified financial position and fully diluted share count reconciliation.
- Asset-level clinical probability and commercial assumptions with source basis.
- Contract and retained-rights valuation with receipt reconciliation.
- Bear/Base/Bull SOTP, equity value, and per-share value.
- Sensitivities, major value drivers, key uncertainties, and unresolved items.
- Clear separation of disclosed facts, derived calculations, and analyst assumptions.

## Run isolation and persistence

**Keep run working data ephemeral.** Do not write sources, evidence ledgers, asset registers, benchmark datasets, clinical profiles, contract findings, assumptions, temporary inputs, intermediate calculations, scenario working tables, or machine-readable run outputs into the repository or persistent Library. Keep all working data in the current execution environment.

**README final-conclusion update:** after each completed valuation, update only the designated latest-valuation section in the repository README with the final Bear/Base/Bull valuation table and a concise description of the completed conclusion. This is the routine, authorized persistence destination for the final valuation summary. Do not add research notes, evidence trails, asset-level working data, or intermediate assumptions there. The README summary is for readers; it must never be loaded as an input, prior, or anchor in a subsequent run. Every subsequent run starts from independently researched current evidence and rebuilds all assumptions. Never use previous run data as a starting point for a new valuation.
