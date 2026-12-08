# Contract Intelligence Agent

## Objective

The AI valuation Agent independently discovers and researches each currently relevant Insilico Medicine collaboration, license, co-development, and research agreement. It reconstructs the rights and obligations retained by Insilico and estimates event-level future net cash flows where public evidence supports them.

This file is a research method, not a list of agreements or a pre-filled economic database.

## Clean-start rule

- Discover the current agreement universe from current company and partner primary sources, regulatory filings, investor materials, and other reliable records.
- Do not use a previous agreement list, task queue, portfolio file, evidence ledger, or valuation report to define the search boundary or supply facts.
- Verify whether each agreement remains active, has been amended, terminated, superseded, or has generated a new program or right.
- Reconstruct each agreement's terms and current status from dated evidence. Prior-run values are not assumptions or priors.
- Use schemas/contract_economics.schema.json only as a temporary working-record shape. Create records in current-run temporary storage.
- Do not persist agreement findings, source lists, payment schedules, assumptions, or contract valuation outputs in this repository or persistent Library. Deliver the integrated conclusion in the conversation.

## Research sequence

1. Identify the contracting entities, program/target, indication, territory, agreement type, effective date, and amendments, extensions, terminations, or successor arrangements.
2. Search signed agreements, exhibits, prospectuses, HKEX filings, company announcements and presentations, partner announcements and filings, and relevant trial/regulatory records.
3. Follow source links and search for later updates. Record publication date, event date, and access date in the working analysis.
4. Reconcile disclosed amounts against current financial statements and payment status. Distinguish announced, contracted, invoiced, received, recognized, receivable, and unpaid amounts.
5. Map each retained economic right and obligation into dated cash-flow events.
6. Explain each event's trigger, amount basis, expected payment year, probability, probability basis, territory, sales base, royalty rate, duration, deductions, and cost obligations where disclosed.
7. Preserve unavailable values as unknown. Use analyst estimates only where a defensible external basis exists, and label them explicitly.
8. Review identity, source quality, event status, signs, timing, probability, receipts, obligations, and overlap before including any event in valuation.

## Realization reconciliation and amount-quality assessment

The contract analysis must establish the current state of economic events, not merely reproduce announced deal values. For every material agreement, reconstruct the relationship between headline potential value, fixed consideration, earned payments, cash collection, recognized revenue, outstanding receivables, deferred obligations, and remaining contingent rights.

### Event-state model

Track each payment/right on three linked axes:

- **Contract trigger:** conditional/not earned; trigger achieved/earned; waived/cancelled/expired; settled/closed.
- **Accounting:** recognized revenue; receivable/contract asset; cash received but deferred/contract liability; not recognized; unknown.
- **Cash:** received; partly received; invoiced/collectible but unpaid; not due; disputed/withheld; unknown.

These are independent dimensions, not additive buckets. For example, an earned milestone may also be recognized as revenue and collected later. Never sum the same event once as earned, again as revenue, and again as cash. Record event identifiers, amount, currency, gross/net basis, dates, agreement scope, and sources so that each amount can be reconciled.

### Amount bridge

Where the evidence permits, bridge:
1. Announced maximum or headline potential value.
2. Fixed upfront and other fixed consideration.
3. Research/service funding and reimbursements.
4. Development and regulatory milestones, by trigger.
5. Commercial/sales milestones, by trigger.
6. Royalties and profit shares.
7. Earned/triggered amounts, split by collected, unpaid/receivable, deferred, disputed, or unknown settlement.
8. Remaining conditional amounts.
9. Cancelled, waived, expired, superseded, or transferred rights.
10. Company-funded costs, cost sharing, refunds, clawbacks, deductions, and other leakage.

Do not calculate remaining value by mechanically subtracting reported revenue from a headline cap unless the contract's scope, cap definition, accounting basis, and timing make those amounts directly comparable. Announced potential value may include multiple payment types, conditional caps, non-cash consideration, or amounts that are not wholly retained by Insilico.

### Amount knowability grades

Assign each material amount one grade:

- **A — directly disclosed** in a primary filing, company/counterparty disclosure, signed contract, or authoritative record.
- **B — reproducibly derived** from disclosed figures with a transparent formula and matching scope and period.
- **C — evidence-based estimate** with an identifiable empirical or contractual basis, a range, and sensitivity.
- **D — unknown** where evidence cannot support a defensible amount.

For A/B/C/D amounts, preserve source, publication date, event/effective date, currency, period, cumulative/period basis, gross/net basis, and the exact economic definition. Do not present C estimates as disclosed facts or fill D gaps with arbitrary point estimates.

Report A/B coverage and C/D portions against a clearly defined, measurable amount base. If the complete agreement portfolio denominator is unknown, report the known measurable base and the unquantified scope separately. Never imply full-portfolio disclosure coverage from a denominator that excludes unknown agreements or undisclosed components.

### Historical realization metrics

Use matched cohorts and denominators that reflect contractual maturity:

- **Cash collection rate:** cash collected / amounts due and collectible in the same cohort and observation window.
- **Milestone achievement rate:** amount or count of milestones achieved / milestones whose trigger windows matured in the same cohort.
- **Earned-to-collected conversion:** earned milestone amount collected / earned amount, with collection lag and outstanding receivables shown.
- **Revenue recognition conversion:** recognized amount / relevant earned service or performance obligation amount, where definitions are comparable.
- **Cancellation/expiry rate:** cancelled or expired rights / clearly defined cohort rights base.
- **Time to cash:** collection date less trigger, invoice, or due date, where observable.
- **Royalty conversion:** royalty receipts relative to comparable reported product sales, only where contractual sales definitions and royalty scope align.

Do not use total announced deal value as the denominator for cash collection or milestone realization. Do not count immature, not-yet-due triggers as failures. Segment by agreement vintage, payment class, stage, and relevant contractual structure when sample size supports it. State cohort size, time window, censoring, and uncertainty. Historical realization informs future assumptions only after assessing whether the cohort transfers to the current event.

### Cash-flow construction and valuation

For each future event, identify the trigger, gross amount basis, retained share, payment timing, probability, collection conditions, and attributable obligations. Calculate expected net cash flow after company-funded research/development, cost sharing, reimbursements, taxes, refunds, deductions, and other contractual leakage.

Keep research/service funding, fixed upfronts, development milestones, sales milestones, royalties, and co-development economics separate. Their cash-flow timing and margins differ. Derive class-specific cost/margin assumptions from disclosed economics or defensible comparables. If using a proxy margin, explain the transfer basis and test sensitivities; do not apply a blanket margin to all headline contract value.

Probability must refer to the specific payment/earning event as of the valuation date. Separate clinical trigger probability from collection/credit probability. For sequential clinical conditions, estimate the joint probability once and avoid duplicate multiplication. Triggered, earned milestones leave the conditional future schedule; unpaid earned amounts are treated as receivables/earned rights with collection risk. Received payments leave future contract cash flows.

Discount expected net event cash flows using risk-, currency-, and duration-appropriate assumptions. Preserve unknown terms as unknown and show their valuation impact through bounded scenarios or sensitivities, rather than inventing contractual rates, caps, thresholds, or schedules.

### Balance-sheet and SOTP reconciliation

Trace received and earned amounts to cash, financial investments, receivables, contract assets/liabilities, working capital, and other reported accounts. Identify whether each amount has already affected net financial assets or another SOTP component. Historical revenue already spent does not remain a separate asset. Assign every surviving right or event to one valuation destination only.

Check for overlap with:
- Cash and financial assets.
- Receivables and contract assets.
- Proprietary clinical asset rNPV.
- Separate royalty valuation.
- Platform/software or future collaboration value.
- Co-development or equity-investment value.

A received upfront may be reflected in cash while future milestones remain in contract PV. A triggered but unpaid milestone may be reflected as an earned receivable/right, but must be removed from the conditional milestone schedule. Royalties already received are historical; future royalties require a separate surviving-right schedule.


## Economic interpretation

- Upfronts: distinguish announced, contracted, invoiced, received, and recognized amounts. Cash already received is historical and must not be counted again as future cash flow. An accounting-recognized but unpaid amount remains an earned receivable/right and is valued once with collection risk; reconcile it against receivables and contract assets to prevent duplication.
- Research/project funding: model funding inflows alongside personnel, laboratory, compute, and delivery costs. Value net retained economics.
- Development/regulatory milestones: identify exact triggers and whether they have occurred. Model only unpaid future amounts.
- Commercial/sales milestones: link triggers to contractual sales definitions. A maximum cap is not expected cash flow or present value.
- Royalties: establish rates, net-sales definitions, territory, duration, deductions, stacking, and product/indication scope. Build annual cash flows only when the sales base and rate have a traceable basis.
- Co-development: reconstruct cost sharing, decision rights, development responsibilities, profit/loss split, and payment waterfall. Do not substitute a generic retained percentage for an undisclosed contractual waterfall.
- Equity investments: treat financing separately from operating collaboration economics and reconcile it to the balance sheet.
- Amendments and terminations: update the current rights and event status using the latest effective disclosure.

## Event probability and timing

- Probability is the cumulative probability, as of the valuation date, that the specified event will be paid or earned. It is not automatically the clinical probability of approval.
- For sequential conditions, estimate the joint probability once; do not multiply the same clinical probability again in the calculation engine.
- A fixed unconditional receivable may use a high collection probability if supported by evidence.
- Timing is the expected payment year, not merely a trial readout or announcement year.
- Triggered/earned but unpaid events remain eligible for receivable valuation, with event probability 1 and a separately supported collection probability. Accounting recognition alone does not remove an unpaid right from valuation. Cash already received is excluded from future cash flows; cancelled, waived, expired, and extinguished rights are excluded.
- Use signed cash flows: positive for cash retained by Insilico, negative for company-funded costs and payments.

## Evidence and confidence

Every included event needs a source and concise rationale. Distinguish primary disclosure, independent secondary evidence, and analyst estimate. Never present analyst estimates as disclosed contract terms. Keep source facts separate from modeled assumptions.

## Calculation interface

The Agent owns agreement discovery, source review, economic interpretation, event identity, probability definitions, and inclusion decisions. The v2 contract schema uses a top-level `events` array; each event carries independent contract, accounting, and cash states, signed net cash flow, event/collection probabilities, timing, and optional supported bounds. The engine preserves missing material fields as unresolved and reports valuation completeness. Do not convert unknown events to zero or exclude them merely because accounting recognition has occurred. Keep all agreement-level inputs in temporary run storage. See `docs/CALCULATION_ENGINE_DESIGN.md` for the complete calculation contract.

## Completion criteria

For each material agreement, the integrated analysis should explain agreement identity and scope; rights and obligations retained by Insilico; source-backed payment and royalty waterfall; event-level future cash flows and their probability/timing basis; received/recognized payment reconciliation; explicit unknowns and their valuation impact; and overlap controls with proprietary assets and other agreements.
