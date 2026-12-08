# Calculation Engine v2 — Event-Based SOTP and rNPV

## Design objective

The AI Agent remains responsible for asset discovery, evidence review, economic interpretation, probability selection, scenario design, and duplicate-value decisions. Python calculates explicit, dated cash flows and reconciliations. The engine does not replace research judgment with a generic per-asset score or a fixed residual premium.

All monetary inputs and outputs are USD millions unless a field states otherwise. Every run supplies its own inputs, assets, and contract portfolio in temporary storage.

## SOTP architecture

The engine builds equity value from separately identified, non-overlapping components:

1. Net financial assets and an explicit working-capital bridge.
2. Remaining signed contract rights and obligations.
3. Proprietary clinical assets by asset and economically distinct indication.
4. Individually identified PCC/discovery programs.
5. Independent platform cash flows.
6. Future collaboration-engine cohorts representing new programs generated after the valuation date.
7. Central corporate-cost cash flows.

The calculation does not add a generic R&D franchise value, AI premium, or residual platform increment. Platform and collaboration value must enter through explicit cash flows and costs. Existing programs and signed rights are excluded from future-program cohorts by identity.

## Event-level cash-flow engine

Each cash-flow event carries:

- `event_id` and, where available, `economic_right_id`.
- `net_cash_flow_usd_m`, with positive values for retained inflows and negative values for costs/obligations.
- `event_probability`, defined from the valuation-date state; `collection_probability` is separate.
- `event_date` or `event_year`.
- Optional low/high amount and probability bounds.
- Optional event-specific `discount_rate` and Bear/Base/Bull overrides.
- Independent `contract_state`, `accounting_state`, and `cash_state`.

The event PV is:

`PV_i = NetCF_i × P(event_i | valuation date) × P(collection_i) / (1 + r_i)^t_i`

For an earned but unpaid milestone, event probability is 1; collection risk is separately estimated. Accounting recognition alone does not remove an unpaid receivable from valuation. Cash already received is excluded from future contract cash flows and reconciled to the balance sheet. Cancelled, waived, expired, and extinguished rights are excluded. Triggered/earned and conditional events remain separate states.

If a material amount, probability, or date is unknown, the event is retained as unresolved. Where low/high bounds exist, the engine reports a PV range while leaving the Base value unresolved. The SOTP output is marked `valuation_complete: false` while material inputs remain unresolved; the known-value subtotal is not presented as a complete valuation.

## Clinical asset rNPV

Each clinical asset is valued using a dated commercial cash-flow schedule and a separate stage-gated development-cost schedule.

- `remaining_transition_chain` contains only conditional transitions still outstanding at the valuation date, or `remaining_success_probability` provides the already-computed joint probability from that state.
- Commercial cash flows are conditional on approval by default. An event may instead declare `probability_basis: joint_from_valuation_date` when its probability already includes the remaining clinical chain. This prevents duplicate probability multiplication.
- Development costs carry `incurrence_probability`: the probability that the specific spend will be incurred from the valuation-date state. Later-stage costs are not deducted as certain when earlier failure avoids them. Bear/Base/Bull may override each cost amount, incurrence probability, timing, and discount rate independently.
- Commercial cash flows and costs are signed and discounted by event timing; event-specific discount rates are supported.
- Self-development and licensing are alternative realization paths only when the Agent explicitly marks them mutually exclusive. The licensing path is valued from its complete event schedule—upfront, milestones, royalties, retained co-development economics, and attributable obligations—not from upfront alone.
- The model does not silently floor a negative asset value to zero. Any abandonment option, committed cost, termination liability, or decision flexibility must be represented explicitly in the cash-flow schedule and interpretation.

The patient-funnel utility accepts disjoint indication/geography segments with sourced population, diagnosis, eligibility, penetration, net price, and retained commercial share. The Agent turns the resulting market build into dated commercial cash flows using asset-specific launch, ramp, exclusivity, and lifecycle evidence; there is no universal fixed ten-year ramp.

## PCC and discovery portfolio

Every program has a unique `program_id` and its own retained economic events and remaining program costs. The engine sums program-level event PVs. It does not use `program_count × one generic upfront × one generic license probability`.

Programs already included as clinical assets or signed contract rights must be assigned a single valuation owner. The Agent uses stable IDs and `economic_right_id` to detect duplicate inclusion. A program can have multiple economically distinct rights, but each right is valued once.

## Future collaboration engine

The future engine values only prospective new-program cohorts created after the valuation date. Each cohort specifies:

- New program count for the cohort vintage.
- Probability of converting a generated program into an external deal.
- Per-deal dated net cash-flow events, separated by upfront, research/service economics, development milestones, commercial milestones, royalties, and other retained rights.
- Cohort-level generation, validation, and delivery costs with their timing and probability of being incurred.
- Program IDs where available, checked against the current clinical/PCC universe.

Event probabilities in the per-deal schedule are conditional on a deal unless otherwise specified; the deal-conversion probability is applied once. Per-deal cash flows and cohort costs are scaled by the cohort size. This creates a traceable platform-output model rather than an arbitrary future collaboration residual.

## Platform and corporate economics

Independent software/platform value is the PV of explicit recurring or service cash flows net of their delivery costs and attributable operating expenses. Research funding, software subscriptions, compute, services, milestones, and royalties retain separate event identities and margins. Central corporate costs are represented as signed dated cash flows. The same cost must not be embedded in platform/asset margins and deducted again centrally.

## Financial assets and capital structure

The financial bridge lists assets and liabilities individually, with direction and classification. Working capital must explicitly be identified as already included in bridge items, not requiring a separate adjustment, or included as a separately quantified surplus/deficit. An omitted working-capital treatment is unresolved.

Convertibles are classified as debt or if-converted. If-converted shares are included in dilution and the corresponding debt claim is excluded from the financial bridge; debt treatment keeps the claim in liabilities and adds no conversion shares. Options use the treasury-stock method at the model-implied share price, not the observed market price. RSUs and other share claims are separately identified. The Agent reconciles treasury shares and ungranted pools from current filings.

## Completeness and duplicate controls

- Inputs must explicitly include clinical assets, discovery programs, platform cash flows, corporate costs, future collaboration cohorts, and a contract event portfolio. An intentionally empty category is represented by an explicit empty list.
- Both asset and contract portfolios carry `universe_complete`. The Agent sets it true only after completing the current-run discovery and reconciliation passes; false keeps the valuation marked incomplete.
- Share inputs explicitly state convertible treatment, convertible shares, RSUs, and option tranches. No omitted share class defaults silently to zero.
- Event/cost IDs and economic-right IDs are unique across SOTP components.
- The same program cannot appear in both the current asset universe and a future cohort.
- Missing values remain unresolved and are counted in the result.
- The engine reports Base PV plus low/high PV bounds where available, unresolved counts, and a completeness flag.
- A completed valuation requires the Agent to resolve material unknowns or show their quantified impact through bounded scenarios before publishing a final point estimate.

## Runtime interface

Run-specific inputs, assets, contracts, and outputs remain in temporary execution storage. The CLI requires explicit `--inputs`, `--assets`, `--contracts`, and `--out` paths. There are no repository-default company-data files or fallback valuation assumptions.

Example:

```bash
python src/model.py \
  --inputs /tmp/run/inputs.json \
  --assets /tmp/run/assets.json \
  --contracts /tmp/run/contracts.json \
  --out /tmp/run/valuation.json
```

The current contract portfolio input uses a top-level `events` array. Each event is a single future retained economic right or obligation; historical payment reconciliation remains a separate research record and is not added to future PV.
