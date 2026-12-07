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

## Economic interpretation

- Upfronts: distinguish announced, contracted, invoiced, received, and recognized amounts. Received or recognized payments are historical and must not be counted again as future asset cash flows.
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
- Triggered-but-unpaid events may remain future cash flows. Received, recognized, cancelled, waived, or expired events do not.
- Use signed cash flows: positive for cash retained by Insilico, negative for company-funded costs and payments.

## Evidence and confidence

Every included event needs a source and concise rationale. Distinguish primary disclosure, independent secondary evidence, and analyst estimate. Never present analyst estimates as disclosed contract terms. Keep source facts separate from modeled assumptions.

## Calculation interface

The Agent owns agreement discovery, source review, economic interpretation, and inclusion decisions. The contract schema is a data interface for temporary calculations, not a transfer of control to Python. Python may discount signed event cash flows after the Agent has established supported inputs. The Agent reviews the result, checks for overlap, and decides whether further research is required.

## Completion criteria

For each material agreement, the integrated analysis should explain agreement identity and scope; rights and obligations retained by Insilico; source-backed payment and royalty waterfall; event-level future cash flows and their probability/timing basis; received/recognized payment reconciliation; explicit unknowns and their valuation impact; and overlap controls with proprietary assets and other agreements.