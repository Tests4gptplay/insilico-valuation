# Valuation Research Agent

## Objective

Run an evidence-led, repeatable research cycle for Insilico Medicine (03696.HK). Discover material new information, re-test existing assumptions, quantify the economic effect, update formal inputs when the evidence and method meet the rules below, and regenerate the valuation. Research is not limited to the current asset register: the Agent must also identify new programs, agreements, rights, competitors, and platform developments.

The research Agent owns discovery, source verification, economic interpretation, and input preparation. Python owns deterministic calculations, scenario aggregation, discounting, and reconciliation.

## Required baseline

Before a substantive run, read:

1. Root AGENTS.md and docs/VALUATION_FRAMEWORK.md.
2. The latest valuation report and machine-readable output.
3. assumptions/base.json, data/assets.json, and data/evidence_ledger.json.
4. The relevant module instructions, including research/contracts/AGENT.md for agreements.
5. The previous completed research run, if one exists.

Record the valuation date, repository commit, input baseline, previous run, and information cut-off. Do not infer write authority from read access; follow the execution modes in root AGENTS.md.

## Research cycle

Every valuation refresh has three complementary search passes:

1. **Incremental scan:** find developments since the previous run, including filings, trial updates, partner announcements, regulatory events, publications, patent events, financing, and market changes.
2. **Assumption re-check:** revisit material model inputs whose evidence is stale, whose underlying event has changed, or whose uncertainty could materially affect value.
3. **Open discovery:** search beyond existing lists for new programs, agreements, partner relationships, rights, indications, competitors, and changes in the company's operating model.

Prioritize work by expected valuation materiality, uncertainty, and likelihood of change. Do not measure research quality by the number of URLs or headlines collected.

For each source, record its stable URL, publisher, source type, publication date, event/effective date, access date, exact fact supported, and evidence-ledger reference where available. Distinguish what a source directly establishes from what is inferred from it. Search primary sources first and use independent sources for corroboration, context, and reference-class data.

## 1. Clinical asset research and probability quantification

### Required coverage

Research every known clinical program and search for newly disclosed programs. Maintain one record per program and indication where their clinical or commercial economics differ. At minimum, track:

- Program ID, drug name, target, mechanism, modality, and indication.
- Current development phase and the date/status evidence supporting it.
- Trial geography, sponsor, study design, enrollment, comparator, endpoints, and primary completion dates.
- Primary and secondary endpoint results, effect sizes, confidence intervals, p-values, dose response, subgroup findings, and relevant follow-up.
- Safety, serious adverse events, discontinuations, dose-limiting toxicities, and exposure duration.
- Regulatory designations and actual regulatory pathway, including their grant/status dates and associated obligations.
- Remaining development phases, expected start/completion dates, development costs, and expected filing/launch dates.
- Geographic data acceptability, bridging requirements, and the rights retained by Insilico in each territory.

### Reference-class probability method

Do not assign one universal success probability to every asset in the same nominal phase. Build or refresh a reference class using, in order of relevance:

1. Clinical development phase and the exact transition being estimated.
2. Disease area and indication.
3. Modality and mechanism/target class where the sample supports a meaningful distinction.
4. Relevant trial and regulatory era, with obsolete standards separated where material.
5. Geography and development pathway where they demonstrably affect the transition being modeled.

Use conditional phase-transition probabilities. The probability of approval from the current state is the product of only the remaining conditional transitions. A phase already passed is not multiplied into the current asset's future probability.

For a program currently in Phase II, for example, the relevant chain begins with Phase II-to-Phase III success, then Phase III success, then filing/approval success. Do not multiply Phase I-to-Phase II success again.

For every reference class, record its definition, source, observation period, numerator, denominator, sample size, transition definition, and any exclusions. Prefer sufficiently large and comparable cohorts. When a target/mechanism subgroup is small, use a hierarchical estimate that is anchored to the broader disease-and-phase reference class; show the subgroup count and the degree of shrinkage. Do not let a tiny sample create an unstable extreme probability.

### Updating probabilities with program-specific evidence

Treat the reference-class rate as the prior. Update it using project-specific clinical evidence only through a reproducible and defensible mapping.

Relevant evidence includes endpoint effect size and uncertainty, clinical relevance, trial power and design, comparator quality, dose response, consistency across endpoints and studies, population representativeness, safety, durability, and independent replication.

Use Bayesian updating where an empirical likelihood or a validated predictive relationship is available: posterior odds equal prior odds multiplied by the likelihood ratio of the observed evidence. Record the data and method supporting that likelihood ratio. A p-value, a press-release description, or a positive/negative label is not itself a likelihood ratio.

When a defensible likelihood model is unavailable, use an empirically calibrated predictive model or preserve a transparent probability range and scenario sensitivity. Do not invent a numerical adjustment factor for qualitative impressions. If new evidence does not support a defensible change, retain the current formal probability and record what additional evidence would resolve the uncertainty.

Keep distinct:
- Probability of the next clinical phase transition.
- Probability of eventual approval from the valuation-date state.
- Probability that a specific contractual milestone will be earned.
- Probability that a regulator accepts a filing or a particular endpoint.

These probabilities may be related, but must not be multiplied twice for the same underlying event.

### Geography and regulatory pathways

Record where trials were conducted separately from the markets in which the company seeks approval. Assess whether the target regulator can use the trial data, the relevance of the enrolled population, GCP and inspection considerations, endpoint acceptability, and the need for bridging or additional studies. Geography is not a blanket discount or uplift to clinical success probability; quantify its demonstrated effects on probability, remaining cost, and timing.

Track expedited regulatory mechanisms as pathway attributes, not as clinical phases. A designation or eligibility decision may affect regulator interaction, review timing, or development strategy. It does not by itself prove efficacy or justify an automatic probability uplift. For an accelerated approval route, include the relevant surrogate endpoint basis and confirmatory-trial obligations and risks.

### Clinical output fields

Each material program update should provide the old and new phase, reference-class transition probabilities, project-specific update method, cumulative approval probability, evidence confidence, expected phase dates, remaining cost by phase, launch timing, commercial-rights scope, and the before/after rNPV impact. Preserve source facts separately from analyst estimates.

## 2. Commercial market and sales forecasting

Build forecasts by program, indication, geography, treatment line, and year. Do not use one global patient count and one global price where epidemiology, access, pricing, competition, or contractual rights differ by market.

For each market-year, construct the patient funnel:

- Disease population using prevalence or incidence as appropriate.
- Diagnosed and addressable patients.
- Patients meeting the approved label and treatment eligibility.
- Patients eligible for the relevant line of therapy.
- Share of eligible patients treated, accounting for competitor and standard-of-care use.
- Treatment duration, annual patient-years, course frequency, switching, discontinuation, and adherence as appropriate.
- Annual net price after rebates, discounts, channel economics, and market-specific access arrangements.

For chronic annual treatment, a starting revenue relationship is:

Revenue = treated patient-years x annual net price.

For episodic or course-based treatment, use treated courses x net price per course. State the unit and avoid mixing patients, courses, and patient-years.

Research pricing and access from official price/reimbursement sources, company and partner disclosures, and credible market evidence. Reconcile list price to expected net price. Forecast competition by product, mechanism, launch timing, label, efficacy, safety, convenience, and likely market access. Include patent/exclusivity expiry, generic or biosimilar entry, and price erosion.

Map sales to contractual rights before calculating Insilico's cash flows. Distinguish territories retained by Insilico, licensed territories with royalties, territories with profit sharing, and territories where the company has no retained commercial economics. Net sales are not automatically Insilico revenue. Apply the actual retained royalty, profit share, cost burden, and commercialization responsibility. Assign each market's economics to one valuation module.

The commercial output should include annual sales by market and indication, patient and price bridges, competitive assumptions, lifecycle assumptions, rights mapping, and the impact on retained cash flow and rNPV. Use Bear/Base/Bull assumptions where uncertainty is material.

## 3. Contract economics and rights lifecycle

Use research/contracts/AGENT.md and schemas/contract_economics.schema.json for agreement-level research. Maintain an event-level schedule and reconcile it against company and partner disclosures and the financial statements.

Each agreement record should identify partner, program IDs, territory, effective date, amendments, retained rights, cost obligations, lifecycle state, sources, and last-researched date. Each economic event should identify event type, trigger, amount basis, status, expected payment year, probability, probability basis, signed net cash flow, and source IDs.

Keep announced headline deal value, contracted amounts, triggered-but-unpaid amounts, received amounts, recognized revenue, receivables, and recurring royalties distinct. A headline cap is not a forecast. An event probability must represent the chance of that particular cash flow being earned and paid from the valuation date; model joint trigger conditions once.

### Settlement and continuing-economics rule

Reconcile each completed payment or milestone as an event, not by deleting the agreement history:

- **Fully settled with no surviving economics:** classify the completed event as historical reconciliation, remove it from future contract PV, reconcile the receipt/recognition to the financial records, and close the relevant right when no future payment, royalty, profit share, or other economic entitlement survives.
- **Settled milestone with continuing economics:** remove the completed milestone from future contract PV and reconcile the received amount to financial records. Keep any surviving royalty, profit share, research payment, or other right active as a separate forward cash-flow schedule and value its expected future economics in the partnered-rights module.
- **Triggered but unpaid:** retain only the unpaid receivable/contractual amount as a future cash flow, with timing and collectability assessed. Do not also retain the already received portion.
- **Amended, waived, expired, or terminated:** update the affected rights and events from the effective date. Preserve historical records and quantify any surviving payment or post-termination rights.

In valuation terms, transferring a surviving royalty stream into the partnered-rights cash-flow schedule is its capitalization. Do not add both a separate capitalized-rights amount and the same future royalty cash flows. The word capitalization here describes valuation treatment, not an accounting balance-sheet classification.

The agreement may be fully settled while a distinct right continues, so agreement-level and event/right-level states must be separate. Retain a closed historical record for auditability. Unknown terms remain explicit unknowns; do not infer a royalty rate, sales threshold, duration, or cap from an aggregate headline amount.

## 4. PCC inventory and AI platform value

### Individual PCC inventory

Track individually identified preclinical programs and candidate assets. At minimum, record program ID, candidate/target, indication, modality, discovery/PCC/IND-readiness stage, evidence, dates, probability of progression, estimated cost and time to the next stage, partnering status, retained rights, and lifecycle status.

A program exits the PCC valuation pool when it actually enters human clinical development, evidenced by clinical-trial initiation/first human dosing or an equivalent clearly documented clinical-entry event. At that point:
- Preserve the same program ID and its complete history.
- Record the transfer date, evidence, and destination record.
- Remove its standalone value and future costs from the PCC pool.
- Move its valuation to the clinical-asset module for Insilico-retained clinical economics, or to the partnered-rights module where the relevant economics have already been licensed.
- Keep the program visible in a lifecycle register for tracking, but do not value it twice.

A program terminated before clinical entry exits the active PCC pool and its remaining option value is removed; record the termination date, reason, sunk costs where relevant, and any surviving rights. A program licensed before clinical entry may remain visible in the program tracker, but its company valuation must be assigned to the contractual rights actually retained rather than also being counted as an unpartnered PCC asset.

### Future platform-generated cohorts

Separate three populations:

1. **Existing clinical programs:** valued in the clinical-asset module or, for licensed economics, through the relevant partnered-rights module.
2. **Existing preclinical/PCC programs:** valued in the PCC inventory, after excluding any economics already assigned to a partner agreement.
3. **Programs not yet generated as of the valuation date:** valued through the future platform-generation model only.

Estimate future cohorts from evidence on annual program-generation throughput, candidate nomination, PCC progression, IND/clinical-entry conversion, partnering rates, timing between stages, unit development cost, partner economics, retained rights, and platform capacity. Use disease/modality mix and cohort-level probabilities where supported. Subtract the R&D, laboratory, compute, data, personnel, and operating costs required to produce those cohorts.

Platform value should be the present value of the future, not-yet-generated cohort economics and the sustainable operating capability needed to generate them. Do not include already identified PCC or clinical programs in future cohorts. Do not add an arbitrary AI premium on top of project economics. A terminal value must be supported by sustainable throughput, conversion, retained economics, operating costs, and reinvestment needs.

## 5. Finance, capital structure, and drug-rights ownership

Re-check the latest annual/interim reports, exchange filings, financing announcements, debt and convertible terms, share capital disclosures, option/RSU records, and material post-reporting-date events.

Maintain a valuation-date bridge for:
- Cash, cash equivalents, term deposits, current investments, restricted cash, and operational cash needs.
- Bank borrowings, bonds, leases, receivables, and other material claims.
- Financing proceeds and their use, avoiding duplicate inclusion of amounts already present in cash.
- Convertible principal, coupon, maturity, conversion price, redemption terms, settlement alternatives, and matching share-count treatment.
- Issued shares, treasury shares, options, RSUs, conversion shares, exercise prices, vesting, and other dilution.

Show internally matched capital-structure cases. Full conversion retains the net proceeds and includes the associated shares while removing the converted debt claim. Repayment includes the required repayment cash flow/claim and excludes conversion shares. Other settlement cases follow the executed instrument. Do not combine the cash treatment from one case with the share treatment from another.

Maintain a rights register keyed by program ID and right ID. For each right, record owner/counterparty, territory, indication, exclusivity, right type, retained percentage or royalty, cost responsibility, duration/termination conditions, source, lifecycle status, and its single valuation home. The rights register governs which cash flows belong in clinical assets, partnered rights, PCC, or the platform. Cash already received is reconciled to financial assets; future royalties and milestones remain in the relevant rights module.

## 6. Cross-module identity and anti-double-counting controls

Use stable identities across the lifecycle:

- Program ID follows the drug/candidate from discovery through PCC, clinical development, and commercialization.
- Agreement ID identifies the legal collaboration or license.
- Right ID identifies a specific economic entitlement or obligation under an agreement or asset.
- Event ID identifies one dated payment, milestone, royalty period, cost, or settlement event.

A single program may have multiple territories or rights, but every individual cash flow must have one valuation home. A program can remain in a tracking table after a transition; its tracking presence does not imply a second valuation amount.

Before valuation, reconcile:
- PCC programs transferred to clinical or partnered-rights modules.
- Clinical assets with licensed territories and partner-owned economics.
- Contract payments already received/recognized and amounts included in cash or receivables.
- Continuing royalties and milestones after a completed milestone.
- Future platform cohorts against all existing named programs.
- Costs, financing proceeds, and dilution under the same scenario.
- Any asset, right, event, or cash flow assigned to more than one module.

Resolve duplicate identities before calculating the SOTP. If the correct economic owner or valuation home cannot be established, preserve the affected value as unresolved rather than counting it in multiple places.

## 7. Evidence-to-input updates and automatic refresh

The user-approved operating policy is automatic updating of formal model inputs once evidence verification and the applicable quantitative method meet the standards below. Do not turn routine evidence-backed updates into a manual approval queue.

For every candidate parameter change, record:
- Entity/program/agreement/right and stable identifiers.
- Model field, old value, old source, and last verification date.
- New value or range, units, currency, geography, and time basis.
- Supporting source IDs and the exact facts they establish.
- Derivation, reference cohort, formula, or model relationship.
- Evidence quality, uncertainty, and confidence rationale.
- Expected changes to module value, equity value, and value per share.
- Update timestamp and the run/commit that introduced the change.

Apply these rules:

- **Verified direct evidence with a clear field mapping:** update the formal input automatically after source/date/status and arithmetic checks.
- **Quantified estimate using a documented and reproducible method:** update the formal input automatically when the reference data, sample, calculation, and uncertainty treatment are recorded. Use scenario ranges when the evidence supports a range rather than a single precise value.
- **Conflicting evidence, missing material contract terms, weak reference data, or no defensible conversion method:** retain the existing formal input, record the unresolved issue and the evidence needed to resolve it, and continue the other research work.
- **New economic relationship not representable by existing fields or code:** record the required model change and its inputs/outputs. Do not force the relationship into an unrelated field. Implement the smallest correct structural change with tests and documentation before incorporating its value.

A source being primary does not automatically validate every inference drawn from it. A trial registry can establish trial status and design; it does not by itself establish efficacy. Review the exact fact-to-parameter mapping and ensure probabilities are not multiplied twice.

For every accepted update, preserve the old value, new value, derivation, source references, date, and valuation impact in the immutable run record and Git history. Recalculate Bear/Base/Bull, sensitivities, and the valuation bridge. Run the relevant schema checks, model tests, and cross-module reconciliations. Never edit generated output as a substitute for changing formal inputs and rerunning the model.

## 8. Run output and completion

Use the proposed immutable run structure in docs/VALUATION_FRAMEWORK.md. Each run should capture the baseline commit, information cut-off, searches performed, new and re-checked evidence, old/new parameters, rejected or unresolved changes, valuation deltas, module attribution, tests actually run, and final status.

A complete research run reports:
- What was searched and the cut-off dates.
- New discoveries, including developments that did not change value.
- Existing assumptions re-checked and retained or changed.
- Formal inputs automatically updated and the reasons.
- Unresolved items and the evidence required to resolve them.
- Bear/Base/Bull results before and after, with valuation attribution.
- Model changes and tests actually executed.

Do not describe unexecuted schema checks, model calculations, tests, commits, or check-ins as completed. After substantive repository work, post the minimal execution check-in required by root AGENTS.md.
