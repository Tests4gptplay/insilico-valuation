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
  --out reports/latest.json
```

Running the model regenerates the full machine-readable calculation output at `reports/latest.json`. The committed file is a concise scenario snapshot for quick review.

## Repository layout

- `src/model.py` — SOTP/rNPV calculation engine.
- `assumptions/base.json` — valuation date, FX, discount rate, share count, cash bridge, and scenario assumptions.
- `data/assets.json` — clinical assets, Rentosertib market build, and partnered-asset register.
- `data/evidence_ledger.json` — source register, evidence classes, cited facts, and unresolved diligence items.
- `reports/latest.json` — concise machine-readable scenario snapshot; regenerated in full by the model.
- `reports/valuation_refresh_2026-12-07.md` — human-readable valuation refresh and interpretation.
- `tests/` — model reconciliation and behavior tests.

## Valuation framework

The model's valuation objective, SOTP structure, asset-level methods, platform economics, risk conventions, capital-structure scenarios, and implementation roadmap are documented in [Valuation Framework](docs/VALUATION_FRAMEWORK.md).

## Model architecture

- **Net financial assets:** reported cash and current investments, less bank borrowings and lease liabilities, plus convertible-bond net proceeds in the full-conversion case.
- **Fully diluted shares:** issued shares excluding treasury, convertible-bond conversion shares, outstanding options' reported issuable/transferrable shares, and relevant RSUs. Ungranted option capacity and treasury shares are disclosed separately.
- **Rentosertib:** bottom-up peak sales from global IPF prevalence, diagnosis, treatment eligibility, penetration, and annual net price; peak sales are converted into risk-adjusted discounted cash flows.
- **Other clinical assets:** asset-level self-development rNPV is compared with a risk-adjusted licensing-option value. The two paths are alternatives and are not added together.
- **Partnered rights:** future milestone and royalty value is included only where a contract-level future cash-flow estimate is supported by reviewed public disclosures. Headline deal caps and amounts already received are not capitalized again.
- **PCC portfolio:** residual portfolio option value is modeled separately using explicit scenario assumptions.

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
