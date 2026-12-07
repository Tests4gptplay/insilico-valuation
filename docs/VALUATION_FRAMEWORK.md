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

**Current implementation:** The asset register records named partners, reported upfronts, milestone receipts, headline deal values, royalty descriptions, and evidence notes. The Git-based Contract Intelligence Agent workflow is defined in `AGENTS.md` and `research/contracts/AGENT.md`. It researches agreement economics and writes event-level findings to `research/contracts/findings/portfolio.json`, conforming to `schemas/contract_economics.schema.json`. The Python model discounts reviewed future cash-flow events using signed net cash flow, event probability, expected payment year, and the model discount rate. Reviewed agreement names replace matching legacy partnered-asset PV rows; unmatched legacy rows remain in the bridge. The initial findings portfolio is empty, so the existing valuation is unchanged until researched agreements are added and reviewed.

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
