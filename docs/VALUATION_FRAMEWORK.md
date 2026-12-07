# Valuation Framework / 估值框架

**Status:** Methodology baseline  
**Valuation model reference date:** 7 December 2026  
**Scope:** Insilico Medicine (03696.HK)  
**Implementation status:** This document distinguishes the intended valuation architecture from the calculations currently implemented in the repository.

## 1. Purpose and valuation object

The model estimates the intrinsic equity value of Insilico Medicine as a continuing AI-enabled biopharmaceutical business at a specified valuation date. It is designed to assess the economic value of the company's financial resources, drug-development assets, partnered rights, and repeatable R&D platform.

The objective is not to derive value from the prevailing share price. Public-market prices and peer-company multiples may be used as external reasonableness checks after the intrinsic valuation has been built independently.

The company has several economically distinct sources of value:

1. **Proprietary drug assets:** value from development and commercialization, licensing, or other realization routes.
2. **Partnered drug and research rights:** contractual milestone, royalty, research-payment, co-development, and other retained economics.
3. **AI drug-discovery and R&D platform:** the capability to repeatedly generate, validate, develop, and partner new programs.
4. **Net financial assets and capital structure:** cash and investments, debt, leases, convertible financing, and dilution.

These sources have different cash-flow profiles and risk drivers. A sum-of-the-parts (SOTP) framework is therefore used, with risk-adjusted net present value (rNPV) as a principal method for clinical drug assets.

## 2. Overall valuation architecture

The intended high-level bridge is:

\[
\begin{aligned}
Equity\ Value ={}& Net\ Financial\ Assets \\
&+ Proprietary\ Drug\ Asset\ Value \\
&+ Early\ Pipeline\ Portfolio\ Value \\
&+ Partnered\ Rights\ Value \\
&+ AI\ R\&D\ Platform\ Value \\
&+ Other\ Separately\ Identifiable\ Operating\ Assets \\
&- Other\ Claims\ and\ Adjustments
\end{aligned}
\]

Per-share value is calculated by dividing equity value by the share count appropriate to the same capital-structure scenario, then applying the stated FX assumption where required.

The architecture is modular. Each economic right or cash flow should be assigned once to the module that best represents its source. The final SOTP bridge must reconcile all modules and disclose any residual or unallocated items.

## 2.1 AI-led hybrid valuation Agent architecture

This repository is a hybrid, AI-led vertical-domain valuation Agent executor. The AI Agent executes the valuation work end to end; Python supplies callable tools that the Agent uses as needed.

- **AI Agent — execution and decision layer:** owns task interpretation, research planning, discovery, source verification, asset and event classification, economic analysis, assumption formation, method selection, tool selection, result review, iteration, and final valuation synthesis.
- **Markdown — domain guidance:** defines the valuation framework, research standards, decision criteria, module methods, and execution expectations. Markdown instructions guide the Agent; they are not a program or workflow payload that must be passed to Python.
- **Python — callable toolkit and execution harness:** exposes deterministic calculation and data-processing capabilities, including probability utilities, rNPV and cash-flow calculations, discounting, aggregation, sensitivity analysis, diagnostics, and validation. The AI Agent chooses when to invoke each capability and how to use its result.
- **Iterative execution:** the Agent may alternate research, estimation, calculation, and review in response to what it learns. It may call the same utility repeatedly as assumptions change. The valuation run is not owned by a fixed, one-way Python pipeline.
- **Schemas and structured records:** define the data required by a specific calculation tool or durable research record. They support precise tool use and reproducibility without constraining the Agent's research reasoning or requiring a complete research-to-Python handoff before work can proceed.

A Python command-line invocation can generate a reproducible calculation snapshot. It is one available operation within the Agent-led valuation run. The AI Agent remains responsible for interpreting the output, resolving inconsistencies, deciding the next research or calculation step, and presenting the final conclusion.

## 3. Valuation modules

### 3.1 Net financial assets

**Purpose:** Establish the value attributable to financial resources and financial claims at the valuation date.

The bridge should separately identify:

- Cash, cash equivalents, term deposits, and current financial investments.
- Bank borrowings and lease liabilities.
- Convertible-bond proceeds and the corresponding conversion or repayment treatment.
- Restricted, pledged, or operationally required cash where material.
- Post-balance-sheet cash movements, clearly labeled as reported facts or scenario assumptions.

A financing receipt must not be counted twice. For example, convertible proceeds belong in the cash bridge, while the associated conversion shares or repayment obligation belong in the matching capital-structure scenario.

**Current implementation:** The model calculates cash and current investments less bank borrowings and lease liabilities, then adds convertible-bond net proceeds. H2 2026 cash movement is an explicit scenario input. The current calculation assumes the full-conversion share-count case across scenarios; a matched conversion/repayment scenario engine remains a design item.

### 3.2 Proprietary clinical drug assets

**Purpose:** Estimate the risk-adjusted economic value of each proprietary or partly retained drug program.

The preferred method is asset-level rNPV:

\[
rNPV_i = PV(Probability\text{-}Weighted\ Retained\ Cash\ Flows_i)
\]

A complete asset model should represent:

- Indication-specific addressable population and patient funnel.
- Clinical stage, evidence quality, and stage-specific probability of success.
- Remaining development costs by phase and year, including the ability to stop spending after failure.
- Launch timing, uptake, peak penetration, pricing, access, and net sales.
- Commercial margins, royalties, manufacturing and commercialization costs where relevant.
- Patent/exclusivity period, competition, price erosion, and post-peak sales decline.
- Geographic rights, co-development arrangements, royalties payable, and the company's retained economic share.
- Alternative realization paths such as self-development, licensing, or co-development.

Where multiple realization paths are mutually exclusive, value the alternatives and select or probability-weight the applicable path. Do not add the full value of mutually exclusive self-development and licensing routes.

**Current implementation:** Rentosertib uses a bottom-up IPF patient funnel and a ten-year sales ramp, with a scenario approval probability, launch year, FCF margin, and a single future-cost PV input. Other clinical assets use peak-sales assumptions, a ten-year ramp, a single approval probability, future-cost PV, retained-share proxies, and in some cases an alternative licensing-upfront option. These are simplified asset-level estimates; detailed phase-by-phase costs, lifecycle erosion, and asset-specific probability trees remain design work.

### 3.3 Early pipeline and portfolio value

**Purpose:** Capture the option value of earlier programs that are not yet represented as mature, separately modeled clinical assets.

A portfolio approach may be appropriate when individual programs have limited public information. The model should identify:

- The number of genuinely distinct programs, after removing overlap with separately modeled clinical and partnered assets.
- Stage and target/indication mix.
- Probability of reaching candidate nomination, IND, clinical proof of concept, and licensing.
- Expected timing and economics of licensing or further development.
- Future discovery, validation, and development costs.
- Correlation among programs, shared platform dependencies, and portfolio concentration.

Portfolio value should be probability-weighted and net of the future costs required to realize it. A simple count multiplied by an assumed upfront payment is a useful sensitivity construct, but a mature estimate should use program cohorts and explicit cash-flow timing.

**Current implementation:** The PCC portfolio is represented by a residual count, scenario-specific assumed license upfronts and probabilities, and future-cost PV. The current Base result is zero after costs. Program-level cohort modeling and overlap reconciliation remain design work.

### 3.4 Partnered drug and research rights

**Purpose:** Value the economic rights retained by Insilico under each external collaboration or license agreement.

Each agreement should be modeled separately and, where possible, decomposed into:

1. **Payments already received or recognized:** reconcile to cash, revenue, receivables, or other reported financial statements. Do not add them again as future asset value.
2. **Contracted but unpaid near-term payments:** model receipt timing, conditions, collectability, and any remaining obligations.
3. **Development and regulatory milestones:** identify each trigger, amount, expected timing, probability, and any costs or obligations required to earn it.
4. **Commercial and sales milestones:** connect triggers to product sales and the relevant contractual definitions.
5. **Royalties:** model the applicable sales base, tier rates, territory, duration, deductions, and payment timing.
6. **Research and service economics:** include recurring research funding or project payments, net of the personnel, laboratory, and other costs needed to deliver the work.
7. **Co-development and shared rights:** model the contractual waterfall, cost-sharing, control, and profit/loss allocation.

Headline deal value is a contingent contractual ceiling or aggregate description, not present value. It should be retained as disclosure context and not capitalized as though it were a guaranteed payment.

Where signed agreement details are unavailable, use disclosed terms and explicit probability/timing assumptions only to the extent supportable. Mark missing terms as diligence items rather than silently treating an undisclosed term as known.

**Current implementation:** The asset register records named partners, reported upfronts, milestone receipts, headline deal values, royalty descriptions, and evidence notes. The Git-based Contract Intelligence Agent workflow is defined in `AGENTS.md` and `research/contracts/AGENT.md`. The AI Agent researches agreement economics and writes event-level findings to `research/contracts/findings/portfolio.json`, conforming to `schemas/contract_economics.schema.json`. When the AI Agent invokes the current Python contract calculation utility, it discounts reviewed future cash-flow events using signed net cash flow, event probability, expected payment year, and the model discount rate. Reviewed agreement names replace matching legacy partnered-asset PV rows; unmatched legacy rows remain in the calculation. The initial findings portfolio is empty, so the existing calculation is unchanged until researched agreements are added and reviewed.

### 3.5 AI R&D platform and continuing business value

**Purpose:** Estimate the economic value of the platform's repeatable ability to generate new drug programs and external collaborations beyond the programs already valued elsewhere in the SOTP.

The platform should be valued as an operating capability with measurable economic outputs, not as an arbitrary premium for using AI.

A suitable framework is a cohort-based operating model, potentially using a multi-year DCF or a probability-weighted project-generation model. Relevant drivers include:

- Number and type of new internal programs generated per year.
- Candidate nomination, IND, clinical-entry, proof-of-concept, and partnering conversion rates.
- Time from discovery to each development milestone.
- Internal-versus-partnered program mix and retained economics.
- Average upfront, research funding, milestone, and royalty economics by program type.
- R&D, laboratory, compute, data, personnel, and general operating costs required to generate those outputs.
- Partner repeat business, renewal, project expansion, and concentration.
- Platform capacity, throughput, productivity, and changes in unit economics over time.

The model must draw a strict boundary between:

- **Existing program value:** already included in proprietary-asset rNPV, early-pipeline value, or partnered-rights PV.
- **Future platform-generated value:** new cohorts and future operating cash flows not already represented by those existing programs.
- **Platform operating costs:** costs required to sustain the future generation capability.

A platform value calculation must not capitalize the same program economics a second time. If a future-project cohort model is used, its project cash flows and associated platform costs should be modeled together. Any terminal value must be supported by sustainable project-generation economics and reinvestment requirements.

**Current implementation:** The scenario input contains separate R&D franchise and AI incremental value fields. They are zero in Bear and Base and are explicit analyst scenario additions in Bull. There is no independently calculated platform operating model or project-cohort engine yet. The platform module described here is the intended methodology, not a currently completed Base-case valuation.

### 3.6 Company-level reconciliation and SOTP controls

**Purpose:** Convert operating-asset values into a coherent equity value while controlling overlap and capital-structure effects.

The reconciliation should check:

- No upfront, milestone, equity investment, or other payment is counted both in financial assets and future partnered rights.
- No program is counted in both the clinical-asset register and residual pipeline portfolio.
- No partnered territory or royalty stream is counted as fully owned proprietary economics.
- No future platform-generated project is also included as an existing program.
- Development and operating costs are assigned to the economic activity that generates the related cash flows.
- Convertible proceeds, repayment obligations, and conversion shares are handled consistently.
- Options, RSUs, treasury shares, and other dilution are treated according to the relevant scenario and instrument terms.
- Currency, valuation date, discount timing, and share-count conventions are consistent across modules.

## 4. Risk, probability, and discount-rate conventions

Risk should be assigned to the model component that represents its economic source.

- **Technical and clinical failure risk:** primarily represented through stage-specific probabilities of success and conditional future spending.
- **Commercial uncertainty:** represented through addressable-market, uptake, pricing, competition, market-access, and lifecycle scenarios.
- **Execution and operating risk:** represented through realistic project throughput, costs, timing, and operating scenarios.
- **Time value and systematic business/financing risk:** represented through discount rates appropriate to the cash-flow type and valuation currency.

The same risk should not be penalized twice without a clear reason. In particular, a clinical probability adjustment and a discount-rate premium should not both be used to represent the same clinical failure risk.

A single discount rate can be retained as a transparent first-pass convention, but the mature model should consider cash-flow-specific rates or clearly justified rate bands. The rate, currency basis, nominal/real convention, and timing convention should be disclosed.

## 5. Convertible financing and dilution scenarios

The enterprise/equity bridge and per-share calculation must use internally consistent financing cases.

At minimum, the model should compare:

| Scenario | Cash / debt treatment | Share-count treatment |
|---|---|---|
| Full conversion | Retain convertible proceeds; remove the converted debt claim | Include conversion shares |
| Repayment at maturity | Include the repayment obligation and its timing | Exclude conversion shares |
| Other contractual settlement | Apply the actual settlement cash-flow and debt treatment | Apply the shares, if any, required by the contract |

The model should use the executed instrument terms, including conversion price, maturity, coupon, redemption provisions, and any settlement alternatives. Scenario probabilities may be used where appropriate, but should be based on explicit assumptions and should not obscure the underlying cases.

**Current implementation:** The current share count includes convertible conversion shares, and net financial assets include the convertible net proceeds. This is a full-conversion convention. A separate repayment case and contract-driven settlement logic have not yet been implemented.

## 6. Scenario design and sensitivity analysis

Bear, Base, and Bull should be coherent business scenarios rather than isolated changes to a few headline assumptions.

Each scenario should consistently define:

- Clinical outcomes and timing.
- Market access, pricing, uptake, and competition.
- Partner-program progress, payment timing, and retained economics.
- Future pipeline generation and platform productivity.
- R&D and operating cost requirements.
- Cash consumption, financing, and capital structure.
- FX and discount-rate assumptions where relevant.

Sensitivity analysis should identify which assumptions drive equity value and per-share value. Key sensitivities should include clinical success probabilities, launch timing, peak penetration, net price, margins, future development costs, partner milestones/royalties, platform cohort productivity, operating costs, discount rates, and convertible settlement.

## 7. Relative valuation as a cross-check

Comparable-company analysis may be used after the intrinsic model is built. Potential reference groups include clinical-stage biotechnology companies, drug-discovery platform businesses, and R&D service/collaboration businesses.

Comparables should be selected according to business model, stage, revenue quality, retained drug economics, R&D intensity, and capital structure. Differences should be explained before applying multiples or interpreting valuation ranges.

Relative valuation is a cross-check on the SOTP/rNPV result. It is not the anchor used to reverse-engineer the intrinsic value from the current share price.

## 8. Current implementation status

The following table records the distinction between repository implementation and the intended methodology as of the model reference date.

| Module | Current repository state | Intended development |
|---|---|---|
| Net financial assets | Implemented as a cash/investment, borrowing, lease, and convertible-proceeds bridge with H2 scenario input | Add matched conversion, repayment, and other contractual settlement cases; reconcile restricted/operating cash |
| Rentosertib | Implemented with patient funnel, scenario peak sales, one approval probability, ten-year ramp, margin, and future-cost PV | Add phase-specific probability/cost tree, detailed lifecycle, territory, and commercial scenarios |
| Other clinical assets | Implemented with asset assumptions, retained-share proxies, approval priors, and optional licensing-upfront alternatives | Improve asset-specific evidence, phase costs, rights waterfalls, and commercial lifecycle |
| PCC portfolio | Implemented as a residual portfolio formula with scenario license assumptions and future-cost PV | Build program cohorts, overlap controls, timing, correlation, and cost curves |
| Partnered rights | Agreement register exists; future milestone and royalty PV fields are summed by the engine | Build agreement-level contractual cash-flow schedules and probability-weighted royalties/milestones |
| AI R&D platform | Scenario fields exist; Base and Bear are zero, Bull contains explicit analyst additions | Build a standalone future-project cohort and operating-cost model, excluding existing program value |
| Company-level SOTP | Scenario bridge and per-share calculation implemented | Add cross-module de-duplication checks and matched capital-structure scenarios |
| Risk and discounting | One 12% discount-rate input and asset/scenario approval probabilities | Separate risk sources, use stage-specific probabilities, and justify cash-flow-specific discount rates |

The current Base-case output is therefore a calculation under the committed inputs and implemented modules. It is not yet a fully modeled valuation of all future platform-generated business or all contractual partnered economics.

## 9. Design principles

The model should follow these principles as it evolves:

1. **Value the whole continuing business:** include existing assets and the future economic output of the platform.
2. **Use evidence before precision:** distinguish reported facts, partner disclosures, industry estimates, and analyst assumptions.
3. **Model economic rights, not headlines:** contractual ceilings and announced aggregate deal values are not present value.
4. **Avoid double counting:** every payment, program, territory, cost, and future cash flow has one valuation home.
5. **Make risk explicit:** show where clinical, commercial, execution, and financing risks enter the model.
6. **Keep scenarios internally consistent:** cash, debt, dilution, asset rights, and timing must match.
7. **Preserve auditability:** material assumptions should be traceable to the evidence ledger or clearly identified as analyst assumptions.
8. **Keep the model reproducible:** calculations should be generated from versioned input files and testable code.

## 10. Open design and diligence agenda

The next methodology work should focus on:

1. Agreement-level economics for the largest partnered programs, including payment receipt/recognition, milestone triggers, royalties, retained rights, and remaining obligations.
2. A future-project cohort model for the AI R&D platform, with project throughput, conversion rates, timing, costs, and retained economics.
3. Phase-specific clinical probability and spending trees, beginning with the highest-value clinical assets.
4. Product lifecycle, patent/exclusivity, competition, pricing, and territory-specific commercial models.
5. Convertible-bond conversion, repayment, and other settlement scenarios based on the executed terms.
6. Discount-rate architecture and explicit separation of clinical, commercial, execution, and time-value risks.
7. Cross-module de-duplication and integrated scenario/sensitivity controls.

These items are a research and model-development agenda. They do not change the committed assumptions or valuation outputs until the relevant evidence, methodology, and implementation are separately reviewed.


## 11. Research execution and iterative valuation workflow

**Status:** Agreed operating methodology. The executable research instructions are maintained in research/valuation/AGENT.md and the contract-specific method remains in research/contracts/AGENT.md. This methodology defines how research and future model updates should operate; it does not imply that every described calculation or automated tool is already implemented.

### 11.1 Purpose of a research run

Each valuation run is an AI-led, repeatable company-research and model-update cycle. The Agent discovers material new information, re-checks important existing assumptions, translates verified evidence into explicit economic variables, and determines whether valuation inputs or model structure should change. The Agent controls the execution and may interleave research, calculation, diagnostics, and revision as the findings require.

The run should start from a recorded valuation date and a known repository/model baseline. It should compare the current information set with the preceding research run, while also revisiting older assumptions when their evidence has become stale, new information challenges them, or their valuation impact makes them important to re-test.

The prevailing share price must not be used as the starting point for intrinsic-value assumptions. Market data may be collected separately for context or a later reasonableness check.

### 11.2 Research coverage and discovery

Research should cover the company as a continuing drug-development and AI R&D business, rather than only the assets already listed in the model. The Agent should search for both updates to known programs and previously unrecorded programs, agreements, rights, obligations, and operating developments.

The recurring research coverage should include:

1. **Corporate finance and capital structure:** annual and interim results, cash and investment balances, cash consumption, revenue recognition, receivables, financing, debt, convertibles, options, RSUs, share issuance, and material post-reporting-date events.
2. **Clinical and preclinical programs:** trial starts and completion, recruitment, protocol or endpoint changes, interim and topline results, safety, regulatory interactions, filing plans, approvals, delays, suspensions, discontinuations, and new candidate nominations.
3. **Partnered programs and agreements:** new collaborations, amendments, target or candidate nominations, research funding, payment events, milestone achievements, changes in development responsibility, territorial rights, cost-sharing, co-development arrangements, royalties, terminations, and partner-reported program progress.
4. **Commercial markets and competition:** disease prevalence and diagnosis, treatment eligibility, standard of care, competing drugs and trial results, pricing, reimbursement, market access, geographic differences, patent and exclusivity developments, and treatment adoption.
5. **AI R&D platform and early pipeline:** program-generation throughput, candidate quality and progression, project-to-IND and project-to-partnership conversion, time and cost per stage, partner repeat business, research capacity, staffing, compute and laboratory requirements, and the economics of future project cohorts.
6. **Intellectual property and regulation:** patents, claims, ownership, licensing scope, patent term, regulatory guidance, clinical requirements, and material changes to the development or commercialization pathway.
7. **External assumptions:** epidemiology, population, currency, financing conditions, industry benchmarks, and comparable-company information when they are relevant to a specific model input or cross-check.

Discovery should not be limited to the existing source register or a static task queue. The Agent should follow references from primary disclosures, search the relevant partner and program names, inspect trial registries and regulatory records, and look for subsequent developments that confirm, refine, or contradict an earlier announcement. New programs and new economic rights should be proposed for inclusion in the model's coverage inventory.

### 11.3 Source verification and evidence representation

For each potentially material finding, record:

- The entity, drug program, agreement, indication, territory, or financial instrument concerned.
- The source title, stable URL, source type, publisher, publication date, event/effective date where different, and access date.
- The exact fact supported by the source and the relevant passage, table, filing section, registry field, or disclosed figure.
- Whether the item is a reported fact, an independently derived calculation, an analyst assumption, or an unresolved question.
- Any corroborating source, conflicting disclosure, later correction, or change in status.
- The existing model field or research question to which the finding may relate.

Prioritize executed agreements, exchange filings, audited and interim reports, company and partner disclosures, clinical-trial registries, regulator records, patent records, and peer-reviewed research according to the question being tested. Reputable independent reporting and industry research may provide context or additional estimates. A source's publication date must be distinguished from the date the underlying event occurred.

The Agent should reconcile new information against the existing evidence ledger and model inputs, not simply append duplicate facts. When sources conflict, preserve the competing evidence and explain the resolution or leave the matter open. A press release announcing an event, a contractual trigger, an invoice, cash receipt, revenue recognition, and an outstanding receivable are different states and should be recorded as such.

### 11.4 Converting evidence into economic variables

A research finding becomes valuation-relevant only after the Agent identifies the economic variable it changes and explains the conversion from evidence to model input.

For every proposed input change, record:

1. **Target:** the affected asset, agreement, project cohort, financial line, capital instrument, or company-level assumption.
2. **Variable:** the model field to be changed or the new field the model needs.
3. **Existing value:** the current input, its source, and the date it was last reviewed.
4. **Proposed value:** the new point estimate or range, with units, currency, territory, and time basis.
5. **Derivation:** the calculation, model relationship, benchmark, or explicit reasoning that converts the evidence into the proposed value.
6. **Risk and uncertainty:** probability, scenario range, confidence rationale, and the evidence that would change the estimate.
7. **Timing and costs:** expected cash-flow dates, remaining development or operating costs, and any conditional spending.
8. **Valuation impact:** the estimated change in asset value, module value, equity value, and per-share value, calculated by the model where the required inputs are available.
9. **Evidence links:** source identifiers supporting the fact and separate source identifiers or explanations supporting the analyst estimate.

The quantitative translation should be appropriate to the information. Examples include updating a patient funnel from epidemiology and diagnosis data; changing clinical transition probabilities from phase-specific evidence; rebuilding a sales curve from net price, eligible patients, penetration, competition, and launch timing; converting a contractual milestone into a dated probability-weighted cash-flow event; estimating royalty streams from contractual rates and a supported net-sales forecast; or translating new project-throughput evidence into a future-program cohort.

The Agent should not create precision unsupported by the evidence. When only a range is supportable, preserve the range and show its Bear/Base/Bull implications or sensitivity rather than silently selecting a precise value. Disclosed contract terms, observed company facts, external benchmarks, derived calculations, and analyst assumptions must remain distinguishable.

### 11.5 From findings to model changes

Research outputs and accepted model inputs serve different purposes.

- **Research findings** record what was discovered, how it was verified, and what it may mean.
- **Input proposals** specify field-level changes, calculations, rationale, and expected valuation impact.
- **Committed model inputs** contain the assumptions selected for the current model version.
- **Model code** implements calculation logic and should change only when the existing model cannot correctly represent a supported economic relationship.
- **Run reports** preserve the research, calculation, comparison, and test evidence for that particular run.

For each proposed change, first determine whether an existing model field can represent the economics. If so, update the input through the repository's normal versioned data files and preserve the prior value and its provenance in the run record and Git history. If no suitable field or calculation exists, describe the missing economic relationship, the required input data, and the expected outputs before changing the model architecture.

A model update should never be made by editing a generated valuation result directly. The calculation output must be regenerated from the committed assumptions, asset data, and structured research findings. Changes to calculation logic should include corresponding tests and documentation.

Before an input is included, reconcile its economic ownership and valuation location. In particular, distinguish historical payments from future cash flows; financing from operating income; gross contract value from retained economics; licensed territories from retained territories; and current programs from future platform-generated cohorts. Assign each economic benefit, cost, and obligation to one valuation location to prevent duplicate inclusion.

### 11.6 Valuation refresh, attribution, and model diagnostics

After applying the selected input changes, the run should regenerate the valuation and compare it with the prior baseline under consistent valuation-date, currency, share-count, and scenario conventions.

The comparison should show:

- Bear, Base, and Bull equity value and value per share before and after the update.
- The absolute and percentage change in each output.
- The contribution of each changed asset, agreement, financial item, or model module to the valuation movement.
- Which new facts caused the change and which changes came from analyst judgment.
- Sensitivity to the largest new or revised assumptions.
- Model coverage gaps and material unknowns that remain.

The Agent should also diagnose whether the current model structure is adequate. Examples include a need for phase-by-phase clinical probability and cost trees, territory-level commercial forecasts, contractual royalty waterfalls, co-development economics, project-cohort economics for the platform, matched convertible settlement cases, or cross-module overlap controls. A structural improvement should be proposed when new evidence exposes a material limitation in the current representation, not merely because a more complex model is possible.

### 11.7 Run records and reproducibility

Each research run should have a unique, immutable record associated with its valuation date and repository baseline. A proposed structure is:

```text
research/runs/<valuation-date>/<run-id>/
    manifest.json
    discovery.md
    evidence.json
    findings.json
    input-proposals.json
    valuation-diff.json
    test-results.md
```

The files should serve the following purposes:

- `manifest.json`: valuation date, run identifier, repository commit, model/input baseline, previous run reference, scope, and completion status.
- `discovery.md`: search coverage, new developments, relevant negative or contradictory developments, and research leads.
- `evidence.json`: source metadata, publication and event dates, supported facts, evidence classification, and cross-references.
- `findings.json`: reconciled facts, calculations, analyst estimates, open questions, and their affected valuation modules.
- `input-proposals.json`: proposed field-level input changes with old values, new values or ranges, derivations, evidence, and review state.
- `valuation-diff.json`: the before/after valuation bridge, per-share impact, module attribution, and sensitivities.
- `test-results.md`: commands actually executed, environment, schema and model checks, test results, and any unresolved failures.

The run record should link to sources and relevant repository files rather than copying large source documents into the model. Completed runs should remain available for comparison; a later run should reference the previous run instead of overwriting its record. Research evidence and run reports should remain separate from runtime and distribution artifacts.

### 11.8 Completion criteria for a research run

A run should report its actual coverage and outcome, including:

- Research areas searched and their information cut-off dates.
- New developments found, including those that did not change valuation.
- Existing assumptions re-checked and whether they were retained or revised.
- Findings that could be quantified and those awaiting further evidence.
- Proposed and committed input changes, clearly distinguished.
- Any model-structure changes and the evidence motivating them.
- Before/after valuation results and a traceable explanation of material changes.
- Tests and validation commands actually executed, with their observed results.

A run is complete as a research exercise when its findings, unresolved questions, and model implications are recorded. A valuation refresh is complete only when the applicable input and calculation changes have been incorporated, the model has been regenerated, and the relevant tests and reconciliations have been executed and recorded.

### 11.9 Relationship to the existing repository

The existing `research/contracts/AGENT.md` remains the specialist method for reconstructing agreement-level economics. Its structured contract findings are one input stream within the wider research process described here.

The research and valuation methodology is maintained in research/valuation/AGENT.md; research/contracts/AGENT.md retains the agreement-specific reconstruction method; and root AGENTS.md governs repository authority, automatic input updates, reproducibility, and execution records. The current Python modules provide callable calculation capabilities, with further quantitative utilities and run-record tooling remaining part of the implementation roadmap. These utilities support the AI Agent's end-to-end execution; they do not independently orchestrate the valuation run. Only behavior present in code and supported by executed tests should be reported as implemented.


## 12. Agreed quantitative methods and lifecycle rules

This section records the agreed method that governs future research runs and model reconstruction. Detailed search instructions, required research fields, and evidence-to-input procedures are maintained in research/valuation/AGENT.md.

### 12.1 Clinical success probability

Clinical probabilities are based on conditional transitions from the asset's valuation-date state, not one generic probability assigned to a phase label.

For a program currently in phase \(s\):

\[
P(\mathrm{approval}\mid s,\mathrm{current\ evidence})
=
\prod_{k \in \mathrm{remaining\ transitions}}
P(\mathrm{transition}_k\mid \mathrm{reached\ state}_k,\mathrm{current\ evidence})
\]

The reference class is selected by transition, development phase, disease/indication, and—where data support a meaningful distinction—modality and target/mechanism class. Every reference class records its observation period, transition definition, numerator, denominator, and sample size. Small target/mechanism samples are anchored to the broader disease-and-phase class through a documented hierarchical estimate.

The reference-class rate is the prior. Project-specific evidence updates it through a reproducible predictive model or Bayesian likelihood update when an empirical likelihood is available. Trial effect size and uncertainty, endpoint relevance, design and power, dose response, consistency, safety, durability, population relevance, and replication inform the update. Qualitative impressions and p-values alone are not numerical likelihood ratios. Where a defensible mapping is unavailable, retain the existing estimate or represent uncertainty as a range rather than inventing an adjustment factor.

Trial geography is assessed through target-market data acceptance, population relevance, inspection/GCP considerations, bridging needs, additional studies, cost, and timing. It does not receive a blanket success-probability discount or uplift. Expedited regulatory designations are tracked separately from clinical phase and may affect pathway, review timing, or obligations; they do not automatically establish efficacy or increase clinical success probability.

### 12.2 Commercial market and sales forecast

Commercial forecasts are built by program, indication, territory, treatment line, and year. The patient funnel distinguishes disease population, diagnosis, label eligibility, line-of-therapy eligibility, treatment adoption, treatment duration, and annual net price.

For annual chronic treatment:

\[
\mathrm{Sales}_{r,i,t}
=
\mathrm{Treated\ patient\ years}_{r,i,t}
\times
\mathrm{Annual\ net\ price}_{r,i,t}
\]

For episodic or course-based treatment, use treatment courses multiplied by net price per course. The units must be explicit.

Forecasts incorporate regional epidemiology, reimbursement and access, standard of care, competitors and launch timing, product differentiation, treatment duration, patent/exclusivity, generic or biosimilar entry, and price erosion. Company cash flow is then derived from the rights actually retained in each territory: owned commercialization, royalties, profit sharing, cost sharing, or no retained commercial right. Net sales must not be treated automatically as Insilico revenue.

### 12.3 Contract settlement and continuing rights

Contract economics are maintained as agreement, right, and event records. Historical receipts, recognized revenue, receivables, triggered-but-unpaid milestones, contingent milestones, and recurring royalties are distinct states.

A completed payment is removed from future contract PV and reconciled to the financial records. If no economic right survives, the relevant right is closed and its future value is zero. If royalties, profit sharing, research payments, or other entitlements continue, the completed event is closed but the surviving right remains active as a dated future cash-flow schedule in the partnered-rights module. A triggered but unpaid amount remains only to the extent unpaid and collectible.

The valuation capitalization of a surviving right is the discounted value of its future retained cash flows. The same future cash flows must not also appear as a separate capitalized asset amount. Agreement history is retained even when an individual right or event is closed.

### 12.4 PCC lifecycle and platform value

A stable Program ID follows each candidate through discovery, PCC, clinical development, and commercialization. A candidate exits the PCC valuation pool when human clinical development has actually begun, supported by trial initiation/first human dosing or an equivalent documented event. The transition preserves identity and history and assigns its valuation to the clinical-asset module or, where those economics have been licensed, to the partnered-rights module.

A terminated candidate exits the active PCC value pool, with its reason and surviving rights recorded. A preclinical program already licensed to a partner may remain in the tracking inventory, but its economic value is assigned to the retained contract rights rather than duplicated in the unpartnered PCC pool.

The AI platform model values future cohorts not yet generated as of the valuation date. Its drivers include annual throughput, candidate progression and conversion rates, stage timing, unit costs, partnering frequency, retained economics, platform capacity, and ongoing operating costs. Existing PCC programs are valued only in the PCC inventory; existing clinical programs only in clinical assets or partnered rights. Neither population is included again in future platform-generated cohorts.

### 12.5 Finance, capital structure, and rights ownership

The financial bridge uses valuation-date cash and investments, restricted/operational cash, debt, leases, financing proceeds, receivables, and other material claims. Convertible scenarios match the cash/debt treatment to the associated share-count treatment: full conversion retains proceeds and includes conversion shares; repayment reflects the repayment claim/cash flow and excludes conversion shares; other cases follow the executed terms.

A rights register records, for each Program ID and Right ID, the owner/counterparty, territory, indication, exclusivity, right type, retained percentage or royalty, costs, duration, termination terms, evidence, lifecycle state, and valuation home. This register determines whether a future economic flow belongs in clinical assets, partnered rights, PCC, or platform value.

### 12.6 Cross-module identity and de-duplication

The model uses four linked identifiers:

| Identifier | Purpose |
|---|---|
| Program ID | The drug/candidate across discovery, PCC, clinical development, and commercialization |
| Agreement ID | The legal collaboration, license, or research agreement |
| Right ID | A specific economic entitlement or obligation and its ownership, territory, and duration |
| Event ID | A dated payment, milestone, royalty period, cost, or settlement event |

A program can remain visible in tracking records after its valuation location changes. Tracking presence does not create a second asset value. Each future cash flow, cost, and obligation has one valuation home. Cash already received is reconciled to financial assets; it is not also capitalized as a future contract receipt.

### 12.7 Automatic formal-input updates

Once the applicable evidence and quantitative method meet the agreed quality standard, the research Agent updates the formal model input automatically, preserves the prior value and provenance, and regenerates the valuation. Routine evidence-backed updates do not wait in a manual approval queue.

Direct verified evidence with a clear field mapping is updated after source, date, status, and arithmetic checks. Quantified estimates are also updated automatically when their reference data, sample, method, assumptions, and uncertainty treatment are reproducible. Bear/Base/Bull ranges are used where the evidence supports ranges.

When evidence conflicts, material contract terms are missing, or no defensible conversion method exists, the existing formal input is retained and the unresolved item is recorded; other supported work continues. When an economic relationship cannot be represented by the current schema or engine, the Agent specifies the missing fields and calculation, then makes the smallest structural change with tests and documentation before using that value.

Each update preserves old and new values, supporting sources, derivation, update date, run identifier, and valuation impact. The run regenerates Bear/Base/Bull outputs and records module attribution, sensitivities, reconciliation results, and tests actually executed.


### 12.8 Pipeline-first clinical classification and matched success-rate research

Clinical success estimation is an evidence-discovery task performed separately for every pipeline. The Agent must first classify the specific asset and the event being estimated, then search for historical cohorts that match that classification, reconcile their definitions, estimate conditional probabilities, and only then feed the result into valuation. The repository's existing datasets are research evidence and examples; they do not define a closed or universal taxonomy, and the Agent must not force a new pipeline into whichever dataset happens to be available.

For each pipeline, first identify the exact disease, indication and subtype; pathology/phenotype; acute/chronic setting; treatment line; symptomatic versus disease-modifying objective; modality; target and mechanism; target validation; patient population; current phase; and remaining transitions. Record uncertainty and alternative classifications. Different indications or materially different trials for the same asset may require separate probability estimates.

Next, define the outcome labels independently: trial primary-endpoint success, overall trial benefit-risk, program phase transition, filing, and regulatory approval. State the unit of analysis and conditional event. A program entering Phase III is not by itself proof that its Phase II primary endpoint succeeded; sponsor discontinuation is not automatically clinical failure.

Build a Clinical Signal Profile for the actual endpoint and trial context. Depending on the indication, relevant features may include onset and observation window, effect magnitude and precision, MCID/responder threshold, dose/exposure response, endpoint validity and reliability, measurement noise, placebo/comparator behavior, event rate, population heterogeneity, durability, safety/therapeutic window, and replication. Select features based on the disease and endpoint; do not assume a universal composite score or identical feature importance across therapeutic areas.

Then actively search for matched historical evidence using primary literature, trial registries, regulatory reviews, and credible development datasets. Match the exact event and phase first, then indication/subtype, mechanism/modality, endpoint family, treatment setting, and trial design where evidence permits. Search for both successful and failed outcomes. If sample size is sparse, broaden one dimension at a time and document each relaxation rather than silently pooling unlike cohorts.

Every benchmark must preserve its source, observation period, unit of analysis, cohort entry rule, outcome definition, numerator, denominator, conditionality, follow-up window, censoring, missing-data treatment, geography, and exclusions. Cumulative LOA, trial endpoint success, and phase-transition rates are different measures and must remain separate.

Use the narrowest defensible cohort and partially pool sparse subgroups toward a well-supported parent cohort. Report sample sizes, prior, prior strength, posterior, uncertainty interval, and sensitivity to alternative parent classes. Project-specific results update the matched prior only through an empirical likelihood or validated predictive relationship. Qualitative observations such as rapid onset or a large-looking effect must not become arbitrary probability multipliers.

Probability outputs must show the classification, alternative classifications considered, benchmark search strategy, selected and rejected cohorts, conditional probability for each remaining transition, cumulative approval probability from the valuation-date state, uncertainty, and valuation impact. Revisit classification when the indication, mechanism, endpoint, population, standard of care, trial design, or evidence base changes.

The current analgesic data in `data/clinical_benchmarks.json` are an example evidence cohort for pain programs. Maher et al.'s cumulative Phase I-to-approval estimates and the separate 2015–2025 late-stage attrition cohort must not be merged or treated as phase-specific endpoint probabilities. For a pain pipeline, the Agent should determine whether acute/chronic, nociceptive/neuropathic, etiology, endpoint instrument, rescue medication, and other distinctions are supported by the available cohort. For a non-pain pipeline, classify and research its own disease- and endpoint-matched cohorts; the analgesic taxonomy is not applied.

Use Beta-Binomial estimates for clearly defined binary cohorts and hierarchical logistic/survival models when record-level data support them. Validate calibration as well as ranking performance, preferably with temporal or external validation. Do not infer phase-specific transition rates from cumulative LOA, double-count a trial result already embedded in the benchmark, or narrow uncertainty beyond what the sample supports.

Geography must distinguish drug origin, sponsor domicile, trial countries, participant population, multiregional design, and target regulator. Estimate geographic effects only from cohorts that match the question and account for bridging, ethnic sensitivity, GCP/inspection, endpoint acceptance, and regulatory requirements. Expedited designations are pathway variables and do not automatically increase clinical efficacy probabilities.

### 12.9 Initial deterministic clinical probability utility

The first callable probability utility is implemented in `src/clinical_probability.py`. The AI Agent selects and supplies the research-backed cohort inputs, invokes the utility when useful, and interprets its output within the wider clinical and valuation analysis. It provides a Beta-Binomial posterior for a defined binary phase-transition cohort, accepts a broader parent-class prior for partial pooling, and multiplies only the conditional transitions supplied for the asset's remaining development path. It separately records trial primary-endpoint outcome and program phase-transition outcome, including unknown outcomes and discontinuation reasons.

The parent prior's effective sample size is an explicit calibrated input. The engine does not infer it from a single aggregate benchmark or qualitative judgment. Its approximate interval is diagnostic; production reporting should use exact Beta quantiles or a validated statistical implementation. Clinical Signal Profile dimensions are stored as evidence features and are not yet converted into numerical probability adjustments. That mapping requires trial-level training data and out-of-sample calibration.

The pain benchmark registry is a source-indexed starting dataset, not yet a complete record-level training cohort. Its cumulative Phase I-to-approval probabilities and later-stage attrition rates remain separate. They are not used as phase-specific transition probabilities by this engine.
