# 03696.HK valuation refresh — 2026-12-07

Net financial assets before H2 scenario: US$866.762m  
Fully diluted shares: 640.561946m

| Scenario | Equity value (US$m) | Value/share (HK$) | Rentosertib peak sales (US$bn) | Rentosertib rNPV (US$m) | Other clinical (US$m) | Partnered future rights PV (US$m) | PCC net value (US$m) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bear | 801.6 | 9.76 | 0.136 | 0.0 | 9.8 | 0.0 | 0.0 |
| base | 935.6 | 11.39 | 0.735 | 58.9 | 9.8 | 0.0 | 0.0 |
| bull | 2529.4 | 30.80 | 4.320 | 1332.8 | 9.8 | 0.0 | 95.0 |

## Share-count reconciliation

- Issued shares excluding treasury: 586.438946m
- Convertible bond conversion shares: 41.174737m
- Outstanding option contracts: 14.993692m
- Shares issuable/transferrable on option exercise: 12.681585m
- Unissued RSUs: 0.266678m
- Treasury shares excluded: 1.92m
- Ungranted post-IPO option pool excluded: 24.055616m

Fully diluted shares used: 640.561946m. The model uses the monthly return's reported underlying shares issuable/transferrable on exercise, rather than the raw option contract count.

## Net-financial-asset reconciliation

- Cash and current investments: US$584.818m
- Bank borrowings: US$14.682m
- Lease liabilities: US$4.974m
- Convertible bond net proceeds: US$301.6m
- H2 2026 base cash movement assumption: US$0m

Net financial assets before H2 scenario: US$866.762m. The convertible proceeds are included together with the conversion shares in the full-conversion case.

## Rentosertib bottom-up base case

- Global IPF prevalent patients: 1,469,100
- Diagnosed share: 20%
- Diagnosed patients: 293,820
- Treatment-eligible share: 75%
- Eligible patients: 220,365
- Peak treatment penetration: 20%
- Peak treated patients: 44,073
- Net annual price: US$16,667
- Peak sales: US$734.565m
- Approval probability: 45%
- Launch year: 2030
- Company FCF margin: 15%
- Future development cost PV: US$60m
- Risk-adjusted Rentosertib rNPV: US$58.9m

The prevalence base is derived from a pooled global prevalence estimate of 17.7 per 100,000 applied to an approximately 8.3bn global population. Diagnosis, eligibility, penetration, net price, margin, launch timing and approval probability are model assumptions or scenario inputs.

## Partnered agreement register

The asset register records named partner agreements and distinguishes reported upfronts, milestone receipts, total contingent contract values, royalty descriptions and future cash-flow PV. Current future milestone and royalty PV is zero where public sources do not provide a contract-level schedule and probability basis. Headline deal values are not treated as present value; received payments are not counted a second time as future cash flows.

Included agreements: Exelixis USP1; Menarini KAT6 and KIF18A; Eli Lilly 2025 and 2026 collaborations; Takeda; SK Biopharmaceuticals; Servier; Qilu; CMS; Tenacia; Hygtia ISM8969; TaiGen ISM4808; Fosun ISM8207; Sanofi; and other historical/regional collaborations.

## Other clinical assets and rights

The clinical asset register separately models Garutadustat/ISM5411, ISM6331 (TEAD), ISM3412 (MAT2A), ISM8969 (NLRP3), ISM4808 (PHD1/2), and ISM8207 (QPCTL). It includes stage, modeled commercial assumptions, approval priors, remaining cost PV and retained economic share.

Base other-clinical value is approximately US$9.8m, largely represented by risk-adjusted licensing-option alternatives for early proprietary assets. For co-developed or regionally licensed assets, the model uses provisional retained-share proxies pending agreement-level economics.

## Scenario bridge

The bear/base/bull outputs combine net financial assets, Rentosertib rNPV, other clinical rNPV, partnered future-rights PV, residual PCC portfolio value, R&D franchise value, AI increment and H2 cash movement. The bull case includes explicit R&D franchise and AI increments as analyst scenario assumptions; these are zero in bear and base.

| Scenario | H2 cash movement (US$m) | R&D franchise (US$m) | AI increment (US$m) |
|---|---:|---:|---:|
| Bear | -75 | 0 | 0 |
| Base | 0 | 0 | 0 |
| Bull | +75 | 100 | 50 |

## Key interpretation and diligence priorities

- November 2026 HKEX monthly return replaces the approximate issued-share figure and provisional dilution estimate.
- Rentosertib's base peak sales are rebuilt from epidemiology and a patient funnel, rather than a top-down US$1.5bn peak-sales assumption.
- Partner deal headline caps are recorded as contingent amounts. They are not capitalized as current value without a contract-level cash-flow schedule and probability assessment.
- Upfronts and milestones already received are not added again to cash or future rights. Receipt status for certain 2026 near-term payments remains a cash/revenue reconciliation item.
- H2 2026 net cash movement remains a visible scenario input (-US$75m / zero / +US$75m) pending a later reported balance sheet.
- Each additional US$100m of risk-adjusted partnered-rights PV adds approximately HK$1.22 per share at the current fully diluted share count and FX assumption.

Open diligence items are maintained in `data/evidence_ledger.json`, including FY2026 cash, detailed option/RSU settlement, executed partner agreements, retained territory economics, and payment receipt/recognition.

## Reproducibility

Run from the repository root:

```bash
python src/model.py
python -m unittest discover -s tests -v
```

The model uses only the Python standard library. The committed `reports/latest.json` is the machine-readable output generated from `assumptions/base.json` and `data/assets.json`.
