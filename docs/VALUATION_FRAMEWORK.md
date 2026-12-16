# Valuation Framework — Research and Decision Outline

This document defines the valuation scope and methods the AI Agent should consider. It is a research checklist and methodological outline, not a database of company facts, current assets, parameter values, or pre-approved assumptions.

## Valuation perimeter

Reconstruct the current economic perimeter from current evidence on every run:
- Cash, cash equivalents, deposits, financial investments, borrowings, leases, convertibles, and other liabilities.
- Issued shares, treasury shares, options, RSUs, convertibles, and other dilution.
- Proprietary clinical assets and economically distinct indications.
- Partnered licenses, research collaborations, co-development programs, royalties, milestones, obligations, and retained territories.
- PCC/discovery programs and platform economics with identifiable economic rights.
- Corporate costs, development spending, tax, financing needs, and other material claims on value.

## Research requirements

For each material item, verify identity, current status, effective date, economic ownership, source quality, and whether its value is already reflected elsewhere. Search primary sources and independently challenge the initial universe. Do not assume the previous asset list is complete or current.

## Clinical asset valuation

Use asset- and indication-specific rNPV where the evidence supports it. Establish the remaining development pathway and costs, matched clinical reference classes, trial endpoint evidence, regulatory path, commercial opportunity, retained rights, and launch economics. Separate endpoint success, phase transition, filing, and approval probabilities. Use conditional probabilities only for transitions remaining at the valuation date.

### Evidence-driven early clinical risk updates

Separate the registry's phase label from completed development events and residual regulatory requirements. Exploratory human PK, tolerability and PD can materially reduce specific remaining development risks before conventional Phase I completion. Evaluate contemporaneous, data-linked public statements by accountable scientific executives as a distinct evidence source, alongside the underlying measurements and trial design. Update the relevant conditional transition and its timing, then propagate the effect through dependent development costs and commercial or licensing cash flows. For indications with rapid observable responses, distinguish experimental human PD from controlled patient outcomes and assess each indication separately. Use matched cohorts and document evidence dependence, calibration or scenario-based uncertainty in the temporary working analysis. See `research/valuation/AGENT.md` for the operating procedure.

## Commercial valuation

Build a bottom-up patient funnel using sourced epidemiology, diagnosis, treatment eligibility, competitive positioning, standard of care, net price, adoption, geography, launch timing, and company economics. Explain each analyst assumption and quantify uncertainty.

## Partnered rights and contracts

Value future net cash flows attributable to the company, including milestones, royalties, research payments, reimbursements, and obligations. Reconcile received or recognized payments against financial statements. Do not capitalize aggregate headline deal values as present value. Avoid overlap between partner cash flows and proprietary asset values.

## Realized economics and contract reconciliation

Before valuing partnered rights, reconstruct their lifecycle and current economic location. Separate contractual trigger status, accounting recognition, and cash collection; these statuses can occur at different times and must not be added together. Reconcile headline potential value into fixed consideration, services/research funding, earned and unpaid milestones, collected amounts, recognized revenue, receivables, deferred obligations, remaining conditional milestones, royalties, cancellations, and company obligations.

Classify amount evidence as directly disclosed (A), reproducibly derived (B), evidence-based estimate with range (C), or unknown (D). Report disclosure coverage only against a defined measurable denominator; preserve undisclosed scope explicitly. Historical realization metrics must use mature, economically comparable cohorts—not maximum headline deal value as a generic denominator. Assess cash collection, milestone achievement, earned-to-collected conversion, cancellation/expiry, and time-to-cash where data permits, including cohort size and observation window.

Trace realized value into valuation-date cash, receivables, contract assets/liabilities, working capital, or other SOTP components. Historical revenue already spent is not a standalone asset. Assign each economic event to one SOTP destination only. Value only surviving retained rights and future net cash flows, with event-specific probability, timing, costs, cost sharing, and class-appropriate margins. Keep service funding, development milestones, sales milestones, royalties, and co-development economics separate. Reconcile all amounts to financial statements and test sensitivities for unknown terms, realization rates, margins, probabilities, timing, and discount rates. Detailed operating instructions are in `research/contracts/AGENT.md`.

## Platform and discovery economics

Include platform or AI-related value only where a distinct and supportable economic mechanism can be identified. Avoid arbitrary residual premiums or duplicate capitalization of the same programs and collaborations.

## Calculation engine v2

The reusable Python model is an event-based SOTP/rNPV calculator. It calculates explicit dated net cash flows and keeps research judgment with the AI Agent. Follow `docs/CALCULATION_ENGINE_DESIGN.md` for the complete design.

The primary SOTP components are net financial assets, remaining signed contract rights, asset/indication-level clinical rNPV, individually valued PCC/discovery programs, explicit platform cash flows, future new-program collaboration cohorts, and central corporate costs. The model has no generic R&D-franchise or AI residual add-on.

Clinical commercial cash flows use only the remaining joint clinical probability. Future development costs are probability-weighted by the chance each spend is incurred. Licensing is a full alternative payment/obligation schedule. PCC programs are valued individually. Future collaboration value is based on new-program cohorts and explicit conversion, per-deal event, and cohort-cost assumptions.

Contract events retain independent contract, accounting, and cash states. Earned unpaid rights remain eligible for receivable valuation; received cash is excluded from future PV. Unknown material inputs remain unresolved, supported ranges are propagated, and each scenario carries a completeness flag. Event IDs and economic-right IDs support single-destination inclusion.

The financial bridge itemizes assets and claims and explicitly reconciles working capital. Convertibles are treated as debt or if-converted. Options use treasury-stock dilution at the model-implied price. Inputs are temporary run data and every category is supplied explicitly, including empty arrays.

## Advanced comparable-company SOTP cross-check

An optional advanced module applies the same SOTP Base architecture to selected listed peers, then compares each peer's independently calculated SOTP equity value with its same-date public-market equity capitalization:

`K_i = Market Capitalization_i / Peer SOTP Base Equity Value_i`

Use equity market capitalization over SOTP equity value, not enterprise value over equity value. Discover and classify peers from current evidence. Calculate US-listed and Hong Kong-listed cohorts separately, and distinguish platform/hybrid peers from traditional clinical-stage biotech peers where the sample permits. Report the arithmetic mean, median, 25th/75th percentiles, sample size, individual coefficients, and transparent sensitivity statistics.

Apply the resulting US and Hong Kong coefficients to the existing Insilico SOTP Base only as separate market-pricing cross-checks. The primary Insilico SOTP Base and Bear/Base/Bull conclusion remain unchanged. Peer SOTP research and calculated coefficients are ephemeral run data; the reusable method is documented in `docs/COMPARABLE_SOTP_ADVANCED.md`.

## Capital structure and SOTP

Reconcile net financial assets and fully diluted shares from current filings. Build Bear/Base/Bull from explicit drivers, then calculate equity and per-share value. State FX and valuation date. Run sensitivity analysis on the assumptions that materially drive value.

## Evidence discipline

For each conclusion distinguish:
- Disclosed facts.
- Derived calculations.
- Analyst assumptions.
- Scenario choices.
- Unresolved unknowns.

This framework supplies the research outline. The AI Agent must discover and verify all current data independently during each run. No numeric examples or prior-run values in repository files should be used as current inputs.
