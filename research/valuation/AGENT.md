# Valuation Research Agent

## Objective

Run an evidence-led, repeatable valuation cycle for Insilico Medicine (03696.HK) as the AI Agent that executes the work from start to finish. Discover material new information, re-test existing assumptions, classify and analyze the company's economics, quantify the effect of evidence, update formal inputs when the applicable standards are met, and produce the integrated valuation. Research is not limited to the current asset register: the Agent must also identify new programs, agreements, rights, competitors, and platform developments.

The AI Agent owns the entire execution: research discovery, source verification, classification, economic interpretation, assumption formation, valuation-method selection, tool orchestration, input updates, diagnostics, result interpretation, and final reporting. The Python package serves as the Agent's callable toolkit and execution harness, exposing deterministic calculations, statistical methods, scenario arithmetic, discounting, data transformation, and reconciliation. The Agent chooses when and how to call those capabilities, interprets their outputs, and decides what to do next.

## Execution model

Treat this repository as a hybrid, AI-led vertical-domain valuation Agent executor.

1. Read and apply the Markdown instructions as the domain methodology and operating guidance for the valuation Agent. These instructions guide the AI; they are not files or prompts that need to be passed into Python.
2. The AI Agent controls the run and makes the research and valuation decisions. It determines the scope, search strategy, classifications, evidence standards, assumptions, methods, next actions, and completion state.
3. Use Python modules and scripts as an on-demand toolkit. Each utility supplies a defined capability—such as probability estimation, rNPV, cash-flow discounting, commercial calculations, SOTP arithmetic, sensitivity analysis, or validation—that the Agent may call when useful.
4. Research and calculation are iterative and may be interleaved. A preliminary calculation may expose a research gap; new evidence may change an input; the Agent can then call the relevant utility again and compare results.
5. Structured files and schemas support particular records and tool calls. They do not prescribe a single mandatory research-to-Python handoff or require the Agent to finish all research before performing calculations.
6. Python results are evidence for the Agent's reasoning, not the final valuation narrative. The Agent reviews assumptions, checks outputs against source evidence and economic logic, explains uncertainty, and owns the final integrated conclusion.

## Who performs this run

The Agent is the AI assistant currently working with this repository. It reads this guidance, researches current sources, evaluates clinical and commercial evidence, determines assumptions and valuation methods, and orchestrates the Python toolkit. There is no separate AI service that must be invoked to make the Agent work.

GitHub Actions is used as a remote Python runner and CI facility when the current AI host needs repository code executed in a clean environment. Actions may compile the Python package, run tests, execute calculation utilities, and return artifacts. The current AI assistant then reads and interprets those results and continues the valuation. Running an Actions workflow is not itself an AI research run.

Do not make the valuation Agent depend on an LLM API key, a second model, or an API-driven agent loop. The AI assistant conducting the task is the Agent. A separately hosted model service is a different deployment option and requires an explicit user decision.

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

### Pipeline-first classification and benchmark discovery

For every valuation run, classify each pipeline independently before selecting or estimating its clinical success probabilities. Do not begin from a fixed disease taxonomy, a preselected therapeutic-area dataset, or the examples already present in the repository. The target pipeline determines which classifications and reference classes need to be researched.

Required sequence:
1. **Define the event being estimated.** Identify the asset's current phase and estimate each remaining conditional event separately: trial primary-endpoint success, overall benefit-risk/development decision, phase transition, filing, and regulatory approval. State the unit of analysis and valuation-date status.
2. **Build the pipeline classification.** Identify the disease and exact indication/subtype; pathology or phenotype; acute/chronic and treatment setting; intended treatment line; symptomatic versus disease-modifying objective; modality; target and mechanism; target validation; and relevant patient population. Record uncertainty and competing classifications rather than forcing an unsupported label.
3. **Characterize clinical signal observability.** For the actual endpoint and trial context, investigate onset and observation window, effect size and precision, MCID/responder threshold, dose/exposure response, endpoint validity/reliability, measurement noise, placebo/comparator behavior, event rate, population heterogeneity, durability, safety/therapeutic window, and replication. Select only dimensions relevant to the disease and endpoint; do not assume every feature has the same meaning across therapeutic areas.
4. **Search for matched historical evidence.** Search primary literature, trial registries, regulatory reviews, and credible development datasets for cohorts matching the event, phase, indication/subtype, mechanism/modality, endpoint family, and trial setting. Broaden one dimension at a time when samples are sparse, recording each relaxation. Search for both successes and failures, ongoing/censored cases, and discontinued programs with reasons.
5. **Reconcile cohort definitions.** For every candidate benchmark record its source, period, unit (trial, drug-indication program, asset, or transition), cohort entry rule, success/failure definition, numerator, denominator, conditionality, follow-up window, censoring, geography, and exclusions. Do not combine incompatible cohorts or mistake cumulative LOA for a phase-specific transition rate.
6. **Estimate and partially pool.** Select the narrowest defensible cohort. Use a hierarchical estimate that shrinks sparse indication/mechanism/endpoint subgroups toward the best-supported parent cohort. Show the subgroup sample size, prior, effective prior strength, posterior, interval, and sensitivity to alternative parent classes. If evidence is inadequate, retain a range or mark the probability unresolved rather than inventing precision.
7. **Update with program-specific evidence.** Use actual trial data and a validated likelihood/predictive relationship to update the matched prior. Preserve effect estimates and uncertainty. Do not convert qualitative impressions into arbitrary probability multipliers. Avoid double-counting evidence already embedded in the transition cohort.
8. **Explain the classification and valuation impact.** Report the chosen classification, alternatives considered, benchmark search strategy, included/excluded cohorts, probability by remaining transition, cumulative approval probability, uncertainty interval, and change to asset/equity value. Record which new evidence would cause reclassification or a probability update.

The classification is a research result, not a permanent hard-coded lookup table. On each refresh, revisit it when the indication, mechanism, endpoint, population, standard of care, trial design, or evidence base changes. A pipeline may require multiple reference classes for different indications or materially different trials.

Do not give a pipeline the success rate of a superficially similar disease or a convenient dataset. Similarity must be justified on the event definition and clinically relevant drivers of development success. If no sufficiently matched cohort exists, use a transparent parent prior with wider uncertainty and identify the missing evidence.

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


### Clinical signal profile and observability

For every clinical program, create or refresh a Clinical Signal Profile for each materially distinct indication and pivotal trial. The profile characterizes how reliably the therapeutic effect can be detected, interpreted, replicated, and translated into a confirmatory study. It is a structured evidence layer used by the probability model, not a subjective score that is multiplied into a benchmark rate.

Required dimensions:

- **Onset and observation window:** pharmacological onset, time to measurable response, endpoint assessment schedule, and whether the expected biological effect can be observed within the trial duration.
- **Effect magnitude and precision:** treatment-placebo or treatment-control difference, standardized effect where appropriate, standard error, confidence interval, and missing-data sensitivity.
- **Clinical relevance:** prespecified minimal clinically important difference (MCID) or other accepted responder threshold, responder distribution, and functional benefit.
- **Dose/exposure response:** dose-response shape, exposure-response relationship, target engagement, dose selection rationale, and evidence of a therapeutic window.
- **Endpoint properties:** objective versus patient-/observer-reported components, validation status, reliability, within-subject variability, inter-rater/site variability, multiplicity, and endpoint hierarchy.
- **Placebo and comparator behavior:** placebo response and variance, active comparator performance, rescue medication, background standard-of-care, and risk of assay sensitivity failure.
- **Consistency and replication:** concordance across endpoints, doses, studies, sites, regions, and prespecified subgroups; independent replication where available.
- **Durability:** persistence of benefit, rebound, tolerance, disease modification versus symptomatic effect, and follow-up completeness.
- **Population heterogeneity:** phenotype, biomarker-defined enrichment, baseline severity, disease duration, comorbidities, and treatment-line differences.
- **Safety and usable exposure:** adverse events, discontinuations, dose reductions, exposure duration, and whether the effective dose can be maintained in a larger/longer trial.

Do not collapse these dimensions into a single hand-assigned "observability score". Preserve raw measurements and categorical descriptors. If a composite feature is used by a statistical model, its construction, scaling, missingness treatment, training cohort, and out-of-sample calibration must be documented.

### Disease- and endpoint-specific reference classes

Reference classes must be as specific as the available data support. Use a hierarchical structure:

1. Therapeutic area and clinical phase transition.
2. Disease family and specific indication/subtype.
3. Disease pathology/phenotype and treatment setting (acute/chronic, first-line/later-line, symptomatic/disease-modifying).
4. Modality, target, mechanism, and target-validation maturity.
5. Endpoint family and its measurement properties.
6. Trial design, sponsor experience, geography, and regulatory pathway where empirically supported.

A pain program must not be grouped simply as "pain". Distinguish at least nociceptive and neuropathic pain, and further separate acute from chronic pain and clinically meaningful etiologies when source data allow. Record the pain model, patient population, background analgesia, endpoint instrument, assessment window, rescue medication, and abuse-potential classification as separate features. Do not assume that fast onset guarantees a higher probability of success; it may improve signal detectability, while placebo response, subjective endpoint noise, patient heterogeneity, durability, safety, and confirmatory-trial reproducibility remain relevant.

The same principle applies to other indications: use disease-specific natural history, endpoint sensitivity, event rate, biomarker availability, placebo response, duration needed to observe benefit, and clinically meaningful effect thresholds. The endpoint/observability profile is an explanatory predictor, not a substitute for indication-specific outcome data.

### Separate outcome labels and denominators

Maintain separate datasets and model targets for:
- Trial-level primary endpoint success (with the prespecified endpoint and analysis population).
- Trial-level overall benefit-risk / development decision, where observable.
- Program-level transition to the next clinical phase.
- Program-level progression to regulatory filing.
- Filing-level regulatory approval.
- Eventual approval from the valuation-date state.

Do not treat a program's administrative advancement as proof that its preceding trial met its primary endpoint. Do not treat sponsor discontinuation as clinical failure unless the evidence supports that classification. Record reasons for discontinuation (efficacy, safety, commercial, financing, strategic, operational, unknown) separately. Preserve censored, ongoing, and unknown-outcome programs as such; do not count them as failures.

Each benchmark record must define its unit of analysis (trial, drug-indication program, asset, or phase transition), cohort entry rule, outcome window, success definition, numerator, denominator, censoring and missing-data treatment, and whether transitions are conditional on reaching the phase. Do not pool unlike units or calculate a transition rate from cumulative LOA values.

### Statistical estimation and calibration

Use a hierarchical model to partially pool sparse subgroups toward their parent reference class. A simple Beta-Binomial estimate may be used for a clearly defined binary transition cohort; richer hierarchical logistic or survival models may be used when record-level data support them. Do not infer a phase-specific transition rate from a Phase I-to-approval LOA.

Project-specific clinical results should update the predictive probability for the next relevant event using a likelihood model or a predictive model validated on comparable historical trials. Include effect size and uncertainty, endpoint properties, trial design/power, dose/exposure response, replication, safety, durability, and population fit. Avoid double counting: if the transition benchmark already incorporates trial outcomes, do not apply a second generic "positive trial" uplift to the same event.

Validate probability calibration separately from discrimination. Report Brier score/log loss and calibration plots or bins where sample size permits; use temporal or external validation rather than random-only splits when possible. A model that ranks programs well but produces poorly calibrated probabilities must not supply the formal point estimate without recalibration.

### Geography, origin, and expedited pathways

Store drug origin, sponsor domicile, trial site countries, participant population, global/multiregional design, and target regulator as distinct fields. Estimate geographic effects only from cohorts that match the question and account for bridging, ethnic sensitivity, GCP/inspection, endpoint acceptance, and regulatory requirements. Do not transfer a China-origin-in-US cohort rate to all US trials or a China-trial cohort rate to all NMPA/FDA pathways.

Record Fast Track, Breakthrough Therapy, Accelerated Approval, Priority Review, Orphan Drug, and comparable designations with grant date, scope, qualifying endpoint, review effect, and confirmatory obligations. These are pathway variables; designation alone does not establish clinical efficacy and is not an automatic probability uplift.

### Example benchmark dataset: analgesic development

The analgesic cohort is one worked example of the general classification-and-benchmark workflow, not a fixed taxonomy or default probability model for other pipelines. Use it when evaluating a pain indication; for every other pipeline, first classify that pipeline and research its own matched evidence. Start with the published Maher et al. 2000–2020 cohort (469 pain development programs / 399 unique active ingredients) as an indication-specific cumulative benchmark: overall Phase I-to-approval 10.4%; nociceptive pain 13.3%; neuropathic pain 7.1%. The reported high-/low-abuse-potential cohorts (27.8% / 4.7%) are descriptive historical associations and must not be interpreted causally or used as a standalone adjustment.

Add the 2015–2025 Pharmaprojects analgesic cohort reported in PAIN Research (2026) as a separate late-stage attrition dataset: Phase II failure 151/238 (63.4%); Phase III failure 49/87 (56.3%). Its outcome definition and cohort window differ from the Maher study; do not merge these rates or convert them into success rates for an individual program without checking the paper's methods and cohort construction.

The pilot must expand beyond these two aggregate studies by extracting trial/program-level records where lawful and available, including indication subtype, mechanism, endpoint instrument, onset/assessment window, effect size, placebo response, dose response, replication, safety, and discontinuation reason. Acute nociceptive pain, chronic nociceptive pain, neuropathic pain, and other etiologies should be separate cohorts when sample sizes permit; otherwise use hierarchical pooling and disclose subgroup counts.

The pilot's first output is a documented benchmark table and Clinical Signal Profile dataset with source-level provenance, cohort definitions, numerator/denominator, and uncertainty. Only after the dataset and outcome labels are reconciled should the probability estimator be fitted and evaluated. Do not alter any Insilico asset's formal probability solely because an aggregate pain benchmark exists; the pain pilot is a method-validation cohort, while Insilico-specific updates require program-matched evidence.
