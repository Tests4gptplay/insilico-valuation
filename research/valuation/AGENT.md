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

### Exploratory human evidence and management assessments

When a PCC or early clinical candidate has received human dosing before completion of the conventional Phase I program, classify its actual evidence maturity separately from its registry phase label. Establish what has been achieved (authorization, first dose, exploratory study completion, human exposure, dose selection) and what is still required (additional authorization, formal safety/tolerability studies, progression to patient studies). A completed exploratory study is a real de-risking event; include the candidate once in the clinical or discovery component according to the resulting economic pathway and value the remaining events.

For the remaining transition into and through Phase I, examine human PK (absorption, exposure proportionality, half-life, variability, exposure relative to predicted efficacious and preclinical toxic levels), observed tolerability and safety, dose escalation, repeat-dose requirements, GLP toxicology, and regulatory readiness. For the following transitions, assess human PD, the strength and duration of the response, controls and repeatability, dose/exposure response, relevance to the intended patient population, therapeutic window, and indication-specific clinical endpoint observability. For analgesics, distinguish acute nociceptive/postoperative pain from chronic neuropathic pain; experimental pain responses in healthy participants and controlled patient efficacy are separate evidence states. Match reference cohorts by novelty, modality, indication, perceived abuse potential where supported, and outcome definition.

Treat public assessments by accountable executives with direct scientific responsibility and access to development data as a distinct qualitative evidence source. Preserve the actual wording and context, whether the claim is explicitly tied to observed data or is a general forecast, the speaker's scientific responsibility, the public disclosure venue and date, and corroboration from filings, trial registries, and reported measurements. A specific, unequivocal, data-linked statement on an imminent clinical transition can support an upward assessment of that transition's conditional probability. Separate the informational value of the speaker's assessment from the underlying disclosed measurements and from any participant's personal experience; multiple accounts of the same study are correlated evidence, not independent trials. Treat a projected phase timetable as a planning input whose feasibility is assessed from the actual development and regulatory path.

Update each affected transition using a matched reference class and the additional evidence relevant to that specific event. If a transferable empirical likelihood ratio is available, update prior odds by that ratio; otherwise use explicitly reasoned analyst scenarios and sensitivity ranges, rather than inventing a numerical likelihood ratio or translating confident language into a completed milestone. Recalculate the joint remaining success probability, stage-gated development expenditures, timing to the next value-inflection event and commercial entry, and any independently supportable changes in licensing optionality. Distinguish improvements in conditional early-stage probability from changes in downstream patient efficacy and approval probability. Use coherent cohort definitions: a directly estimated cumulative probability from a path-based cohort need not equal separately estimated stage rates multiplied together.

Keep the newly discovered candidate-level evidence, probability calculations and scenario inputs in temporary run storage. The latest completed valuation conclusion is the only routine publication of run results.

## Calculation engine v2 — research-to-value mapping

The calculation engine is event-based. The Agent must complete the economic interpretation before constructing its temporary inputs.

### Clinical assets
- Create a separate record for each asset and economically distinct indication when rights, endpoint, market, or development path differ materially.
- Supply only the remaining clinical transition chain from the valuation-date state, or a single joint remaining-success probability. Do not include completed transitions again.
- Supply dated commercial net cash flows. The default event probability is conditional on approval and is multiplied by the remaining clinical success probability once. Use `probability_basis: joint_from_valuation_date` only when the event probability already includes the remaining clinical chain.
- Supply each future development spend separately with its own `incurrence_probability`, date, amount, and attributable obligations. Estimate the chance the spend is actually incurred from the current state; do not deduct all later-stage costs as certain.
- Build licensing alternatives from all retained upfronts, milestones, royalties, co-development economics, and attributable obligations. Mark paths mutually exclusive only when the economics establish that choice.

### PCC/discovery programs
- Assign stable unique program IDs and reconstruct each program's own stage, rights, retained events, probabilities, dates, and remaining costs.
- Keep a program in either its clinical-asset schedule or discovery portfolio, according to its current state and economic treatment. Do not value the same program in both.
- Do not compress a heterogeneous PCC portfolio into a generic count × upfront × licensing probability formula.

### Contracts and receivables
- Supply one event per economically distinct right or obligation, with unique event IDs and economic-right IDs where possible.
- Keep contract trigger, accounting, and cash states independent. Accounting recognition does not itself extinguish an unpaid receivable. An earned unpaid amount uses event probability 1 and a separately supported collection probability.
- Use signed net cash flows after retained-share allocation, cost sharing, taxes, refunds, and other leakage. Use event-specific dates and discount rates where economically justified.
- Preserve unknown amount/probability/timing fields as unresolved. Supply low/high bounds only where evidence supports them. The engine's known-value subtotal and range do not constitute a complete valuation while material unresolved items remain.

### Platform and future collaboration engine
- Value current platform/service activity from explicit dated net cash flows and associated costs.
- Model future collaboration engine by new-program cohorts: program production, deal-conversion probability, per-deal event schedules, and cohort-level generation/validation/delivery costs.
- Future cohorts represent new programs created after the valuation date. Exclude every current clinical/PCC program and signed contract right by identity.
- Deduct central corporate costs once. Do not also bury the same costs in asset or platform margins.

### Financial bridge and dilution
- Itemize financial assets and liabilities. State whether working capital is already in those items, requires no separate adjustment, or is a separately quantified surplus/deficit.
- Treat convertibles as debt or if-converted. When converted, include the resulting shares and remove the corresponding debt claim; when debt, retain the claim and add no conversion shares.
- Calculate options by treasury-stock method using the model-implied per-share value, not the observed market price. Reconcile RSUs, treasury shares, and ungranted pools separately.

See `docs/CALCULATION_ENGINE_DESIGN.md` for the full calculation contract and `schemas/valuation_inputs.schema.json`, `schemas/asset_portfolio.schema.json`, and `schemas/contract_economics.schema.json` for temporary record shapes. Both asset and contract inputs must declare `universe_complete`; share inputs must explicitly classify convertibles, RSUs, and option tranches.

## Realized contract economics, disclosure quality, and valuation reconciliation

Every valuation run must reconstruct the lifecycle of partnered economics before valuing the remaining contract portfolio. The objective is to determine (a) what has already been earned, recognized, or collected; (b) what amounts are publicly knowable; (c) where the resulting economic value exists at the valuation date; and (d) what enforceable or contingent rights remain. This is a methodology requirement, not a pre-filled contract list or company-data template.

### Separate three dimensions

Do not force cash, accounting, and contractual status into one mutually exclusive label. Track each economic event along three linked dimensions:

1. **Contract/event status:** conditional and not yet earned; trigger achieved/earned; waived, cancelled, expired, or otherwise extinguished; settled/closed.
2. **Accounting status:** revenue recognized; receivable or contract asset recorded; cash received but revenue deferred/contract liability recorded; not yet recognized; accounting treatment not publicly determinable.
3. **Cash status:** received, partly received, invoiced/collectible but unpaid, not yet due, disputed/withheld, or unknown.

A single event may be earned, recognized, and received at different dates. Reconcile the dates and amounts without adding overlapping labels together. Distinguish announced maximum deal value, contracted upfront, service/research funding, development milestones, regulatory milestones, sales milestones, royalties, reimbursements, equity consideration, and co-development economics. Do not treat a headline deal cap as a homogeneous cash-flow pool.

### Rebuild an amount bridge

For each agreement and economically distinct payment/right, where evidence permits, reconcile:

- Announced headline or maximum potential value and its stated scope.
- Upfront and other fixed consideration, including contracted, invoiced, received, and recognized amounts.
- Earned/triggered milestone amounts, separated into received, receivable/unpaid, deferred, disputed, or unknown settlement status.
- Revenue recognized for research, development, services, or other performance obligations.
- Remaining conditional milestone amounts by trigger and contractual cap.
- Royalties and other sales-linked rights already earned/received versus future sales-linked rights.
- Amounts cancelled, waived, expired, superseded, or no longer retained by the company.
- Company obligations, cost sharing, refunds, clawbacks, taxes, deductions, and other leakage affecting net retained economics.

Use a consistent agreement-level and portfolio-level bridge. The bridge must explain how the disclosed headline amount relates to the remaining economic rights; it must not assume that headline value equals current remaining contract value. Where disclosures do not permit a complete reconciliation, quantify the known portion, state the unresolved balance or range, and explain the consequence for valuation.

### Amount knowability and evidence quality

Classify every material amount:

- **A — directly disclosed:** explicitly quantified by the company, counterparty, filing, contract, or authoritative record.
- **B — reproducibly derived:** calculable from disclosed figures with a transparent formula and matching scope/period.
- **C — evidence-based estimate:** not disclosed directly, but bounded by identifiable evidence and a defensible method; provide a range and sensitivity.
- **D — unknown:** insufficient evidence for a defensible amount; preserve as unknown and explain its possible valuation impact.

For each amount record currency, gross/net basis, period, recognition/cash basis, agreement scope, source, publication/event date, and whether the value is cumulative or period-specific. Never convert an unknown amount into a precise point estimate merely to complete a table. Do not infer confidential rates, caps, thresholds, or schedules from aggregate deal headlines without an independent basis.

Report disclosure coverage using a denominator whose scope is itself measurable and defined. For example, quantify the share of the *identified and quantifiable agreement amount base* that is A/B, and separately show the C-estimated and D-unknown portions. If the full denominator is not disclosed or cannot be reconstructed, say so and report only the measurable coverage; do not present a misleading percentage of the entire portfolio.

### Historical realization and maturity metrics

Calculate only metrics with economically comparable numerators and denominators. At minimum, assess where data permits:

- Cash collection rate: cash collected divided by amounts contractually due/collectible in the same cohort and observation window.
- Earned-milestone realization: milestones achieved divided by milestones whose triggers became observable/matured in the cohort; separately show amounts earned and amounts collected.
- Revenue recognition: recognized revenue against the relevant service/performance obligation or earned amount, with accounting timing explained.
- Contract survival/cancellation: affected agreement or right value divided by a clearly defined cohort base.
- Time-to-cash: elapsed time from trigger/invoice/recognition to collection, where dates are available.
- Royalty conversion: reported royalty receipts relative to the relevant disclosed sales base, only where the contractual sales definition and royalty scope are comparable.

Do not divide cumulative cash receipts by a maximum headline deal cap and call the result a realization rate. Exclude not-yet-matured milestones from failure denominators. Segment historical observations by payment type, agreement vintage, development stage, and other economically relevant characteristics when sample size permits. Report sample size, observation window, cohort definition, censoring, and uncertainty. Use historical results to calibrate future event probabilities and collection assumptions only when transferability is justified; do not apply one portfolio-wide rate indiscriminately.

### Map realized value into the valuation exactly once

Historical revenue is not automatically a current asset. Trace each realized amount to its valuation-date economic location:

- Cash still held: included in cash/financial assets, net of restrictions and relevant liabilities.
- Receivables or contract assets: included only after checking recoverability, timing, impairment, and whether already included in working-capital/net-asset adjustments.
- Earned but unpaid contractual rights: value the enforceable collectible amount and timing, after confirming it is not already captured in receivables or another asset.
- Deferred cash/contract liabilities: recognize the corresponding performance obligation or delivery cost; do not treat the cash receipt as unrestricted net value.
- Historical income already spent on R&D or operations: do not add it back as a standalone asset. Its remaining effect is reflected through current assets/liabilities and the separately valued future rights or capabilities that still exist.
- Rights or cash flows already valued in clinical assets, royalties, platform economics, or another SOTP component: assign a single owner and remove the overlap.

Maintain an explicit inclusion map linking each economic event to one—and only one—SOTP destination. A received upfront may be reflected in current cash while the remaining future milestones are valued separately. A triggered milestone exits the conditional future-event schedule; if unpaid, it moves to the appropriate receivable/earned-right treatment rather than disappearing or remaining in the conditional schedule.

### Value only the remaining retained economics

For each future event, estimate expected net cash flow from the valuation date:

E[Net CF_t] = contractual gross payment × probability of payment/earning × retained share − attributable company-funded costs, cost sharing, taxes, and other contractual leakage.

Define the event and probability from the valuation-date state. Use clinical probabilities only for clinical conditions still outstanding; do not multiply the same clinical transition twice. Collection probability for an already earned fixed receivable is a separate credit/collection question. Use expected payment timing, not merely announcement or trial-readout timing.

Discount event-level net cash flows using a rate appropriate to their risk, currency, duration, and economic nature. Keep research/service funding, development milestones, sales milestones, royalties, reimbursements, and co-development profit shares as distinct cash-flow classes. Apply class-specific cost and margin assumptions where supported; do not apply a single generic cash-flow margin to all agreement value without reconciling the actual obligations and cost structure. If a margin proxy is necessary, identify its empirical basis, explain why it transfers, and test a range.

### Required reconciliation and review outputs

The working analysis must show:
- Contract headline value versus identified fixed and contingent components.
- Amounts earned, recognized, collected, receivable, deferred, unpaid, cancelled/expired, and unknown, with overlapping accounting/cash statuses clearly reconciled.
- A/B/C/D amount-quality classification and measurable disclosure coverage.
- Historical realization metrics with cohort definitions, maturity, sample sizes, and uncertainty.
- Current balance-sheet/working-capital location of realized value.
- Remaining retained contractual rights and event-level net cash-flow assumptions.
- A single-destination SOTP inclusion map and duplicate-value checks against clinical assets, royalties, financial assets, and future collaboration economics.
- Sensitivity of contract value and total per-share value to unknown amounts, realization assumptions, event probabilities, timing, costs/margins, and discount rates.

These are run-time research and calculation outputs. Keep them ephemeral; do not commit agreement-level amounts, evidence ledgers, historical metric values, assumptions, or working schedules to the repository or persistent Library. Persist methodology only, plus the separately authorized final valuation conclusion in README after a completed valuation.

## Contract and partnered-rights research

Follow `research/contracts/AGENT.md`. Identify each agreement and underlying program/right separately. Reconcile signed/publicly disclosed economics, payment status, obligations, milestone triggers, royalties, cost sharing, territories, sublicensing, and surviving rights. Model only future net cash flows attributable to Insilico. Avoid double counting received payments in cash and SOTP.

## Commercial and platform valuation

Build indication-specific patient funnels and geographic commercial assumptions from current epidemiology, treatment guidelines, standards of care, competitive products, pricing, and access evidence. For platform and discovery collaborations, identify a measurable economic basis such as contracted research cash flows, validated program-level rights, or separately supportable future cash flows. Do not insert a residual AI/platform premium without an independent valuation basis.

## Advanced comparable-company SOTP cross-check

When this advanced module is requested or authorized, follow `docs/COMPARABLE_SOTP_ADVANCED.md`. It is a separate market-pricing analysis that supplements the primary intrinsic valuation.

- Keep the completed Insilico SOTP Base and Bear/Base/Bull conclusion intact. Do not replace, overwrite, blend, or re-anchor the primary valuation as part of this module.
- Rebuild a same-method SOTP Base independently for each selected listed peer. Apply the same economic component definitions, valuation conventions, and double-counting controls; set genuinely absent components to zero and preserve unsupported or undisclosed components as unknown/ranges.
- Only after each peer SOTP is complete, calculate its market coefficient: same-date equity market capitalization divided by independently calculated SOTP Base equity value. Keep the numerator and denominator on the same equity-value basis.
- Discover and classify the peer universe from current evidence. Calculate US-listed and Hong Kong-listed coefficients and statistics separately. Keep platform/hybrid and traditional clinical-stage groups separately visible where the sample permits.
- Report the arithmetic mean as the average coefficient, plus median, quartiles, sample size, individual observations, and transparent sensitivity analysis. Show raw statistics before any supplementary trimmed/weighted analysis.
- Apply the US and Hong Kong statistics to the existing Insilico SOTP Base only to produce separate implied market-pricing cross-checks. Convert to per-share values using freshly verified target-company diluted shares and consistent FX.
- Do not use market prices or peer coefficients as inputs to peer SOTP calculations. Do not add the market overlay to the primary SOTP or feed it back into its assumptions.
- Keep peer research, source ledgers, peer asset registers, calculations, and coefficient tables ephemeral. Persist the reusable methodology only.

The advanced cross-check deliverable should identify the peer universe and exclusions, each peer's SOTP bridge and market-cap reconciliation, company-level coefficients, US/HK statistics, target-company implied values, and all material comparability and overlap issues.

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
