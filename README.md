# Insilico Medicine (03696.HK) — Evidence-led Valuation Model

A reproducible sum-of-the-parts (SOTP) and risk-adjusted net present value (rNPV) model for Insilico Medicine. The model separates reported financial resources, clinical-asset economics, partnered rights, and platform-related scenario assumptions.

**Valuation date:** 7 December 2026  
**Reporting currency:** US dollars (USD millions), with per-share values translated to Hong Kong dollars using the stated FX assumption.

## Latest model output

| Scenario | Equity value (USD m) | Value per share (HKD) |
|---|---:|---:|
| Bear | 801.6 | 9.76 |
| Base | 935.6 | 11.39 |
| Bull | 2,529.4 | 30.80 |

These are model outputs under the assumptions committed in this repository. Review `reports/valuation_refresh_2026-12-07.md` for the full valuation bridge, sensitivity discussion, and diligence priorities.

## Agent execution model

This repository is a hybrid, AI-led vertical-domain valuation Agent executor. The AI Agent owns the complete valuation run: it plans and performs research, verifies evidence, classifies assets and events, forms assumptions, selects valuation methods, invokes tools, reviews results, iterates, and produces the final valuation.

The Markdown instructions provide the domain methodology and operating guidance for the Agent. Python modules form the Agent's callable toolkit and execution harness for deterministic calculations, statistical methods, data transformations, diagnostics, and reproducible reconciliations. The Agent decides when and how to call these utilities, interprets their outputs, and determines the next action. Research and calculation can alternate throughout the run; the Python CLI is one available calculation operation, not a separate workflow owner.

## Run

Requires Python 3.10+; the model uses only the Python standard library.

```bash
python src/model.py
python -m unittest discover -s tests -v
```

Optional paths:

```bash
python src/model.py \
  --inputs assumptions/base.json \
  --assets data/assets.json \
  --contracts research/contracts/findings/portfolio.json \
  --out reports/latest.json
```

These commands invoke the Python calculation utility directly and regenerate the machine-readable output at `reports/latest.json`. During an Agent-led valuation run, the AI decides when to invoke this operation, reviews its results, and continues the research or calculation cycle as needed. The committed file is a concise scenario snapshot for quick review.

## Repository layout

- `src/model.py` — SOTP/rNPV calculation engine.
- `assumptions/base.json` — valuation date, FX, discount rate, share count, cash bridge, and scenario assumptions.
- `data/assets.json` — clinical assets, Rentosertib market build, and partnered-asset register.
- `data/evidence_ledger.json` — source register, evidence classes, cited facts, and unresolved diligence items.
- `AGENTS.md`, `research/valuation/AGENT.md`, and `research/contracts/AGENT.md` — repository, integrated valuation-research, and contract-research Agent instructions.
- `research/contracts/findings/portfolio.json` — structured contract research records that the AI Agent may use when invoking contract valuation calculations.
- `schemas/contract_economics.schema.json` — machine-readable contract research output schema.
- `research/contracts/tasks/README.md` — initial agreement research queue.
- `reports/latest.json` — concise machine-readable scenario snapshot; regenerated in full by the model.
- `reports/valuation_refresh_2026-12-07.md` — human-readable valuation refresh and interpretation.
- `tests/` — model reconciliation and behavior tests.

## Valuation framework

The model's valuation objective, SOTP structure, asset-level methods, platform economics, risk conventions, capital-structure scenarios, and implementation roadmap are documented in [Valuation Framework](docs/VALUATION_FRAMEWORK.md).

## Agent-driven contract research

The integrated valuation research instructions in `research/valuation/AGENT.md` define recurring research across clinical probability, territory-level commercial forecasts, contract economics, PCC lifecycle, platform cohorts, finance, and capital structure. The root `AGENTS.md` defines repository authority and automatic formal-input update rules. `research/contracts/AGENT.md` provides the specialist method for reconstructing retained agreement rights and obligations and writing event-level findings to `research/contracts/findings/portfolio.json`.

The findings schema is `schemas/contract_economics.schema.json`. Each agreement starts as `review_status: "draft"`; the AI Agent changes it to `review_status: "reviewed"` after reviewing its evidence, payment reconciliation, event timing, probabilities, and retained economics. When the Agent invokes the current Python contract calculation utility, the utility uses reviewed agreements and future-cash-flow events. Reviewed agreement names replace matching legacy partnered-asset PV rows, avoiding duplicate inclusion; unmatched legacy rows remain in the calculation.

Run the valuation with the contract findings file:

```bash
python src/model.py --contracts research/contracts/findings/portfolio.json
```

The Python contract calculation utility discounts each signed event cash flow using its event probability and expected payment year when invoked by the AI Agent. Scenario-specific event assumptions can be supplied for bear, base, and bull. Historical receipts and disclosure-only headline values remain outside future contract PV.

## Model architecture

- **Net financial assets:** reported cash and current investments, less bank borrowings and lease liabilities, plus convertible-bond net proceeds in the full-conversion case.
- **Fully diluted shares:** issued shares excluding treasury, convertible-bond conversion shares, outstanding options' reported issuable/transferrable shares, and relevant RSUs. Ungranted option capacity and treasury shares are disclosed separately.
- **Rentosertib:** bottom-up peak sales from global IPF prevalence, diagnosis, treatment eligibility, penetration, and annual net price; peak sales are converted into risk-adjusted discounted cash flows.
- **Other clinical assets:** asset-level self-development rNPV is compared with a risk-adjusted licensing-option value. The two paths are alternatives and are not added together.
- **Partnered rights:** future milestone and royalty value is included only where a contract-level future cash-flow estimate is supported by reviewed public disclosures. Headline deal caps and amounts already received are not capitalized again.
- **PCC portfolio:** residual portfolio option value is modeled separately using explicit scenario assumptions.

## Clinical probability model

Clinical probability estimation is available as a callable utility in `src/clinical_probability.py`. It supports conditional phase-transition estimates with parent-class priors and keeps trial endpoint outcomes separate from program progression. The AI Agent classifies each pipeline, researches the relevant evidence, supplies the selected cohort inputs, and interprets the utility's output.

- **Research method:** [Clinical research instructions](research/valuation/AGENT.md)
- **Evidence inputs:** [Clinical benchmark registry](data/clinical_benchmarks.json)
- **Program/trial data structure:** [Clinical Signal Profile schema](schemas/clinical_signal_profile.schema.json)
- **Implementation tests:** `tests/test_clinical_probability.py`

The Agent first classifies each pipeline and its remaining clinical events, then researches matched disease-, mechanism-, endpoint-, and trial-specific historical cohorts before estimating probabilities. The analgesic datasets are example evidence for pain programs; they do not define the model's fixed taxonomy or default probabilities.

## Evidence and assumptions

Every material input is traceable to `data/evidence_ledger.json`, `assumptions/base.json`, or `data/assets.json`. The evidence ledger distinguishes regulatory/company/partner primary disclosures, peer-reviewed or industry sources, and analyst assumptions. Items requiring signed-contract detail or later financial disclosure remain listed as open diligence items.

Key conventions:

- Monetary values in the calculation engine are USD millions unless a field explicitly says otherwise.
- The full-conversion share-count case includes both convertible proceeds and conversion shares.
- Upfront payments already received are not added again as future partnered value.
- Partner deal headline values are contingent totals, not present values.
- H2 2026 net cash movement is a scenario input pending a subsequent reported balance sheet.
- The model output is sensitive to clinical probabilities, commercial assumptions, discount rate, and the timing/retention of partnered economics. These assumptions are exposed in the input files rather than hidden in code.

## Reproducibility

The model uses only the Python standard library. The committed assumptions and asset register reproduce the valuation outputs shown above; run the commands to regenerate the full calculation detail and execute the tests.

## Support / 支持项目

[GitHub Sponsors](https://github.com/sponsors/Tests4gptplay) · [Ko-fi](https://ko-fi.com/kou392350) · [支付宝 / Alipay](https://github.com/Tests4gptplay/insilico-valuation/blob/main/SPONSOR.md)
