# Insilico Medicine (03696.HK) — AI-led Valuation Toolkit

An AI-led valuation research and calculation toolkit for Insilico Medicine. The repository contains domain methodology, research procedures, schemas, and reusable Python calculations. The AI Agent independently discovers and verifies the current company facts and builds each valuation from a clean start.

## Agent execution model

The AI assistant conducting the run is the Agent. It owns research planning, source verification, asset and agreement discovery, assumption formation, valuation-method selection, Python tool orchestration, result review, and the final conclusion. Markdown provides the research and valuation outline; Python provides callable calculations and analytical utilities. Research and calculation can alternate iteratively.

GitHub Actions validates the Python toolkit. It does not independently perform research or generate a current valuation.

## Latest valuation conclusion

**Valuation date: 2026-12-08** · **Currency: USD; HKD per-share values translated at USD/HKD 7.8**

| Scenario | Equity value (USD m) | Implied value per share (HKD) |
|---|---:|---:|
| Bear | 747 | 9.22 |
| Base | 1,182 | 14.50 |
| Bull | 1,850 | 22.61 |

The clean-start intrinsic SOTP Base is approximately **USD 1.18 billion**, or **HK$14.50 per share**, using approximately **635.8 million fully diluted shares** under the model-implied treasury-stock method. The Base components are net financial assets of approximately USD 856m; remaining retained contractual rights of USD 140m; clinical-asset rNPV of USD 356m; individually assessed early-stage PCC value of USD 50m; independent software/platform DCF of USD 35m; future collaboration cohorts of USD 45m; and present value of central operating costs of approximately USD 300m.

The financial bridge starts from the latest disclosed 30 June 2026 cash and financial-investment balances, adds the approximately USD 301.6m net proceeds from the August 2026 convertible-bond issue, and reconciles receivables, borrowings, leases, payables and the estimated cost of outstanding contract-performance obligations. The convertible is treated on an if-converted basis: its proceeds remain in financial resources and the 41.175m potential conversion shares are included in dilution. November 2026 issued shares, treasury shares, outstanding options and RSUs are reflected in the share calculation. Post-June operating cash movements are scenario-tested because a later balance sheet has not been published.

Clinical rNPV is assigned to Insilico-retained proprietary programs. Partnered clinical programs are valued through the future contractual economics retained by Insilico, rather than capitalized again as wholly owned drug assets. The Rentosertib estimate incorporates the Phase IIa efficacy signal and the subsequent Phase III start while retaining the uncertainty associated with a small Phase IIa study and longer-duration confirmation. The ISM6331 estimate reflects its early human response signal and ongoing dose selection. Headline collaboration caps are not treated as present value: only risk-adjusted future retained cash flows are included, and historical receipts are reflected through financial resources rather than counted again.

The scenario spread is driven by clinical transition and commercial adoption assumptions, future milestone and royalty realization, early-stage program conversion, post-period financial movements, and the duration of central operating costs. The intrinsic SOTP above is the current valuation conclusion. Comparable-company market-pricing analysis is a separate cross-check and is not included in the intrinsic SOTP.


This section records the current valuation estimate. On each new valuation run, independently reconstruct current facts, rights, evidence, and assumptions; do not use this table as a starting value. Keep research materials and intermediate calculations out of README and the repository.

### ISM9528 per-share sensitivity · 16 December 2026

The [15 December close](https://www.laohu8.com/m/hq/s/03696/) was **HK$32.36**. The published Base of **HK$14.50** sits 55.2% below that close. The December 8 summary does not itemize ISM9528, so the amount already included is unknown.

[Exploratory human exposure](https://www.hkexnews.hk/listedco/listconews/sehk/2026/1117/2026111701273.pdf) and the reported management assessment support testing a stronger early advancement outlook. The table isolates the effect of raising the probability of reaching Phase II from **67.2%** ([historical lower-abuse-potential pain cohort, Table 1](https://doi.org/10.1097/ALN.0000000000004265)) to **90%** in an optimistic stress test. Both probabilities assume formal Phase I starts. The interview provides no calibrated probability.

| Net value conditional on Phase II entry, discounted to today (USD m) | Incremental equity (USD m) | Increment per share (HKD) | Illustrative Base if the benchmark was embedded (HKD) |
|---:|---:|---:|---:|
| 25 | 5.70 | 0.07 | 14.57 |
| 50 | 11.40 | 0.14 | 14.64 |
| 100 | 22.80 | 0.28 | 14.78 |

These hypothetical values include downstream risks, retained economics and future costs. The calculation holds earlier costs fixed and assumes certain Phase I initiation. Multiply the increment by the probability of initiation if lower. Under this probability change, each USD 50m of conditional net value adds HK$0.14 at the published dilution and FX. The interview alone cannot establish the asset's dollar value or a revised company price target.

## Run isolation

No current asset register, valuation assumptions, evidence ledger, benchmark dataset, prior report, or scenario output is pre-filled in this repository. Every run must independently establish the valuation date and reconstruct the company’s financial position, capital structure, clinical and discovery assets, partnered rights, market assumptions, and relevant clinical reference classes from current sources.

Schemas define the structure of temporary runtime records. They do not supply facts or default values. Keep working data and Python input JSON in temporary execution storage. Do not commit research findings, source collections, assumptions, intermediate calculations, or valuation outputs. Deliver the final conclusion in the conversation; persist it only when the user explicitly requests that deliverable.

## Python toolkit

Requires Python 3.10+ and uses the standard library.

Run utility tests with: python -m unittest discover -s tests -v

The event-based v2 calculation engine accepts run-specific inputs, assets, and contract events through required --inputs, --assets, and --contracts paths. Input structures are defined in `schemas/valuation_inputs.schema.json`, `schemas/asset_portfolio.schema.json`, and `schemas/contract_economics.schema.json`. Output is written only to the required --out path. Create all files in temporary execution storage for the current run; the repository contains no fallback company-data inputs.

Example invocation: python src/model.py --inputs /tmp/run/inputs.json --assets /tmp/run/assets.json --contracts /tmp/run/contracts.json --out /tmp/run/valuation.json


## Repository map

- AGENTS.md — execution architecture, clean-start rules, evidence discipline, and persistence policy.
- research/valuation/AGENT.md — detailed valuation research and analysis procedure.
- research/contracts/AGENT.md — contract and retained-rights research method.
- docs/VALUATION_FRAMEWORK.md — valuation scope and methodology outline.
- docs/CALCULATION_ENGINE_DESIGN.md — event-based SOTP/rNPV calculation architecture and runtime contract.
- schemas/valuation_inputs.schema.json — run-specific financial, capital-structure, and scenario input shape.
- schemas/asset_portfolio.schema.json — clinical, discovery, platform, corporate-cost, and future-collaboration input shape.
- docs/COMPARABLE_SOTP_ADVANCED.md — advanced comparable-company SOTP and US/Hong Kong market-pricing methodology.
- schemas/ — temporary valuation-input, asset-portfolio, and contract-event data contracts.
- src/ — reusable probability and valuation calculation utilities.
- tests/ — calculation utility tests.
- assumptions/, data/, reports/ — explanatory placeholders only; no run data is stored there.

## Valuation methodology

The framework covers current net financial assets and dilution, proprietary clinical-asset rNPV, event-level partnered rights, individually valued PCC/discovery programs, explicit platform cash flows, future collaboration cohorts, central corporate costs, scenario construction, and sensitivity analysis. The Agent must establish the current perimeter and evidence independently on each run.

## Advanced valuation: comparable-company SOTP market pricing

The advanced cross-market comparison has been rebuilt using a fresh, same-method peer SOTP Base for each selected company. Market capitalization is measured at the 7 December 2026 close; peer financial and operating information uses the latest available 2026 disclosures. All values below are USD millions unless stated otherwise. Hong Kong market capitalizations are translated at USD/HKD 7.8.

### Current comparable-company cross-check

| Cohort | n | Mean K | Median K | 25th–75th percentile K | Implied Insilico equity value at Base (mean / median, USD m) | Implied value per share (mean / median, HKD) |
|---|---:|---:|---:|---:|---:|---:|
| US-listed | 6 | 2.45x | 1.72x | 1.64x–2.85x | 2,900 / 2,032 | 35.58 / 24.92 |
| Hong Kong-listed | 3 | 1.62x | 1.66x | 1.49x–1.76x | 1,911 / 1,962 | 23.45 / 24.07 |

The US mean is elevated by Absci's high observed coefficient. Excluding Absci as a transparent sensitivity—not as the primary statistic—reduces the US arithmetic mean K to **1.89x**, implying approximately **USD 2.23bn / HK$27.37 per share**. The US median remains **1.72x / HK$24.92**. The Hong Kong cohort has three observations; its mean and median are descriptive and sensitive to individual peer composition.

### Peer SOTP and market coefficients

| Market | Company | Market capitalization | Peer SOTP Base | K |
|---|---|---:|---:|---:|
| US | Schrödinger (SDGR) | 1,840 | 1,140 | 1.61x |
| US | Recursion (RXRX) | 1,940 | 1,129 | 1.72x |
| US | Absci (ABSI) | 1,870 | 354 | 5.28x |
| US | Relay Therapeutics (RLAY) | 4,250 | 1,319 | 3.22x |
| US | Iambic Therapeutics (IAM) | 938 | 805 | 1.17x |
| US | Generate Biomedicines (GENB) | 1,640 | 954 | 1.72x |
| Hong Kong | XtalPi (2228.HK) | 2,656 | 1,600 | 1.66x |
| Hong Kong | METiS TechBio (7666.HK) | 1,049 | 790 | 1.33x |
| Hong Kong | Ascentage Pharma (6855.HK) | 1,472 | 790 | 1.86x |

Peer SOTP Base estimates use the same economic component map: net financial assets and working capital, remaining signed rights, proprietary clinical assets, early discovery programs, independently supportable platform cash flows, incremental future collaboration economics, and central operating costs. Components absent from a peer are zero. The estimates are deliberately coarse, consistent with the requested broad peer pass; company-level SOTP values are analyst reconstructions from public disclosures rather than company-reported valuations.

### Application to Insilico

The current intrinsic Base remains **USD 1,182m / HK$14.50 per share**. Applying the peer coefficients only as separate market-pricing cross-checks gives:

- **US cohort:** mean-based HK$35.58; median-based HK$24.92 per share.
- **Hong Kong cohort:** mean-based HK$23.45; median-based HK$24.07 per share.
- **US outlier sensitivity (excluding Absci):** mean-based HK$27.37 per share.

The US median and Hong Kong median converge around **HK$24–25 per share**. The US arithmetic mean is materially higher because the Absci coefficient is 5.28x. This comparison therefore points to a market-pricing overlay above the intrinsic Base, with the central peer signal closer to HK$24–25 than the unadjusted US mean. It does not change the primary intrinsic SOTP or its Bear/Base/Bull values.

Peer selection and valuation-date facts were refreshed for this pass. Market capitalization uses equity value, not enterprise value; peer SOTP denominators are equity values after the peer-level financial and operating claims bridge.
