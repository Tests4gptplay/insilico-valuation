# Insilico Medicine (03696.HK) — AI-led Valuation Toolkit

An AI-led valuation research and calculation toolkit for Insilico Medicine. The repository contains domain methodology, research procedures, schemas, and reusable Python calculations. The AI Agent independently discovers and verifies the current company facts and builds each valuation from a clean start.

## Agent execution model

The AI assistant conducting the run is the Agent. It owns research planning, source verification, asset and agreement discovery, assumption formation, valuation-method selection, Python tool orchestration, result review, and the final conclusion. Markdown provides the research and valuation outline; Python provides callable calculations and analytical utilities. Research and calculation can alternate iteratively.

GitHub Actions validates the Python toolkit. It does not independently perform research or generate a current valuation.

## Latest valuation conclusion

**16 December 2026 · Intrinsic SOTP · Partial coverage · USD/HKD 7.8**

| Scenario | Equity estimate (USD m) | Diluted shares (m) | Value per share (HKD) |
|---|---:|---:|---:|
| Bear | 507.7 | 630.19 | 6.28 |
| Base | 967.5 | 635.79 | **11.87** |
| Bull | 3,137.6 | 640.67 | 38.20 |

The event-based model estimates Base equity at **USD 967.5m**. Net financial assets contribute USD 807.6m, clinical programs USD 267.9m, modeled partner payments USD 27.1m, discovery programs USD 9.1m and software USD 14.9m. Future collaboration cohorts consume a net USD 0.6m and central expenses reduce value by USD 158.5m. Figures are rounded. The calculation assumes bond conversion and uses treasury-stock dilution.

Rentosertib contributes USD 159.2m in Base. The largest upside depends on successful development outside China and commercial uptake. ISM9528's modeled self-development cash flows yield approximately −USD 1.0m in Base after expected development costs and USD 180.5m in Bull. The scenarios reflect different patient outcomes, launch dates and adoption. The model values continued development and leaves the option to license or discontinue unpriced.

**Coverage.** The engine flags incomplete coverage. Post-June cash movements, option strikes and partner payments are estimates. Undisclosed royalties, additional milestones and unquantified program rights remain unresolved. The results are scenario estimates for the modeled scope.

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

## Historical comparable-company analysis · December 2026\n\nThe following comparison uses the December 8 valuation and December 7 market data. It predates the December 16 intrinsic scenarios.

The advanced cross-market comparison has been rebuilt using a fresh, same-method peer SOTP Base for each selected company. Market capitalization is measured at the 7 December 2026 close; peer financial and operating information uses the latest available 2026 disclosures. All values below are USD millions unless stated otherwise. Hong Kong market capitalizations are translated at USD/HKD 7.8.

### December 8 comparable-company cross-check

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

The December 8 intrinsic Base was **USD 1,182m / HK$14.50 per share**. Applying the peer coefficients only as separate market-pricing cross-checks gives:

- **US cohort:** mean-based HK$35.58; median-based HK$24.92 per share.
- **Hong Kong cohort:** mean-based HK$23.45; median-based HK$24.07 per share.
- **US outlier sensitivity (excluding Absci):** mean-based HK$27.37 per share.

The US median and Hong Kong median converge around **HK$24–25 per share**. The US arithmetic mean is materially higher because the Absci coefficient is 5.28x. This comparison therefore points to a market-pricing overlay above the intrinsic Base, with the central peer signal closer to HK$24–25 than the unadjusted US mean. 

Peer selection and valuation-date facts were refreshed for this pass. Market capitalization uses equity value, not enterprise value; peer SOTP denominators are equity values after the peer-level financial and operating claims bridge.
