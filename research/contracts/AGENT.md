# Contract Intelligence Agent

## Objective

The AI valuation Agent researches each Insilico Medicine collaboration, license, co-development, and research agreement; reconstructs the economic rights retained by Insilico; and records event-level cash-flow findings for the integrated valuation.

The task is to understand the economics of the agreement, not merely extract headline numbers. This Markdown file guides the AI Agent's research and judgment. It is not passed to Python as a workflow script.

## Required research sequence

1. Read the matching agreement row in `data/assets.json`, relevant evidence-ledger entries, the current valuation report, and this instruction.
2. Identify the contracting entities, program/target, indication, territory, agreement type, effective date, and any amendments, extensions, terminations, or successor arrangements.
3. Search in this order:
   - Signed agreement, exhibit, prospectus, HKEX filing, or other regulatory disclosure.
   - Insilico announcement, investor presentation, interim/annual report.
   - Partner announcement, partner filing, partner investor materials.
   - Trial registries, regulatory disclosures, patents, and credible industry sources for program status and event timing.
4. Follow source links and search for later updates. Record publication date and the date the source was accessed.
5. Reconcile every disclosed amount against the existing asset register and evidence ledger. Identify amounts already received, recognized as revenue, recorded as receivables, or included in cash.
6. Map each retained economic right and obligation into one or more dated cash-flow events.
7. Explain each event's trigger, amount basis, expected year, probability, probability basis, territory, sales base, rate, duration, deductions, and cost obligations where disclosed.
8. If a value or term is not public, preserve it as unknown. Use a range or an explicit analyst scenario only when a defensible external basis exists; label it as an analyst estimate and cite that basis.
9. Write the agreement result to `research/contracts/findings/portfolio.json`, following `schemas/contract_economics.schema.json`. Keep `review_status: "draft"` until the result has been independently checked.
10. Update `data/evidence_ledger.json` for material new sources and explain changes in the task note.

## Economic interpretation rules

- **Upfronts:** distinguish announced, contracted, invoiced, received, and recognized amounts. A payment already received or recognized is historical, not a future asset cash flow.
- **Research/project funding:** model payment schedules as inflows and the associated personnel, laboratory, compute, and delivery costs as outflows. The relevant value is the net retained economics.
- **Development/regulatory milestones:** identify the exact trigger and whether it has already occurred. Model only unpaid future amounts.
- **Commercial/sales milestones:** link the trigger to the contractual sales definition and avoid treating the maximum cap as an expected payment.
- **Royalties:** identify rate tiers, net-sales definitions, territory, duration, deductions, royalty stacking, and product/indication scope. Build annual event rows only where sales and rate assumptions have a traceable basis.
- **Co-development:** reconstruct cost-sharing, decision rights, development responsibilities, profit/loss split, and any upfront/milestone waterfall. Do not substitute a generic 50% share for an undisclosed contractual waterfall.
- **Equity investments:** treat financing proceeds separately from operating collaboration economics; reconcile them to the balance sheet.
- **Terminations and amendments:** update the affected event statuses and preserve the history/source trail.

## Event probability and timing

- `probability` is the cumulative probability, as of the valuation date, that the specified event will be paid/earned. It is not automatically the clinical probability of approval.
- For a milestone requiring several sequential conditions, estimate the joint probability once. Do not multiply the same clinical probability again in the Python model.
- A fixed, unconditional receivable with high collectability may use a probability close to 1; explain the basis.
- Timing is the expected payment year, not merely the year of a trial readout or milestone announcement.
- Use the agreement's valuation-date status. A triggered-but-unpaid event can remain a future cash flow; a received, recognized, cancelled, waived, or expired event cannot.
- Use signed `cash_flow_usd_m`: positive for cash retained by Insilico, negative for Insilico-funded costs or payments.

## Evidence and confidence

Every included event must have at least one source reference and a concise rationale. Source references should point to stable URLs and, where possible, an evidence-ledger ID. Mark evidence as:
- `primary`: signed agreement, filing, company/partner primary disclosure, registry, or regulator.
- `secondary`: reputable independent reporting or industry research.
- `analyst_estimate`: a modeled amount, probability, or timing derived from disclosed facts and explicitly stated assumptions.

Never present analyst estimates as disclosed contract terms. Keep source facts and model assumptions in separate fields.

## Structured calculation input

The AI Agent owns agreement research, source review, economic interpretation, and the decision to include or exclude each event. The resulting JSON is a structured research record and a data interface for calculation tools; it is not a transfer of execution control from the Agent to Python.

Python is available to the Agent as a callable toolkit and execution harness. The Agent may invoke the contract calculation utility with this record, inspect the result, revise its research or assumptions, and call the utility again as needed.

When the Agent chooses to invoke the current Python valuation utility with this file, the utility reads only agreements marked `review_status: "reviewed"` and events marked `valuation_treatment: "future_cash_flow"`. It discounts signed expected cash flows using the event probability and year. The utility does not infer missing contract terms. The AI Agent remains responsible for deciding whether the findings are sufficiently supported, interpreting the calculation, checking for overlap, and continuing the valuation run.

Agreement names must exactly match the corresponding `name` in `data/assets.json` whenever the agreement is already present there. This lets the calculation replace that row's legacy future-PV fields rather than add a duplicate.

## Deliverable

For each agreement, provide:
- Agreement identity and scope.
- Rights and obligations retained by Insilico.
- Source-backed payment and royalty waterfall.
- Event-level cash-flow schedule.
- Probability and timing rationale.
- Received/recognized payment reconciliation.
- Explicit unknowns and diligence questions.
- Review status and update date.

Prioritize agreements with material disclosed economics or active programs, including Lilly 2026, Exelixis USP1, Menarini KAT6/KIF18A, Takeda, SK, Servier, Qilu, CMS, Tenacia, Hygtia, Fosun, and Sanofi.
