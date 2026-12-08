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

The scenario spread is driven by clinical transition and commercial adoption assumptions, future milestone and royalty realization, early-stage program conversion, post-period financial movements, and the duration of central operating costs. The intrinsic SOTP is the primary valuation. The comparable-company section below is a historical prior-run cross-check and is not an input to this clean-start Base estimate; it will be rebuilt after the primary SOTP is finalized.

This section records the current valuation estimate. On each new valuation run, independently reconstruct current facts, rights, evidence, and assumptions; do not use this table as a starting value. Keep research materials and intermediate calculations out of README and the repository.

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

The repository also defines an advanced cross-market valuation module. It applies the same SOTP Base methodology independently to selected comparable companies, then calculates each company's market-pricing coefficient:

`K = Public-market equity capitalization / Comparable-company SOTP Base equity value`

The analysis keeps **US-listed and Hong Kong-listed companies in separate cohorts**, reports the arithmetic mean alongside the median and quartiles, and distinguishes AI/platform hybrids from traditional clinical-stage biotech companies where the sample supports that split. The resulting US and Hong Kong coefficients are applied to Insilico's existing SOTP Base as separate market-pricing cross-checks.

This advanced module **does not replace or modify the latest intrinsic SOTP Base or its Bear/Base/Bull conclusion**. Peer research, peer SOTP calculations, and observed coefficients are rebuilt for each authorized run and remain temporary working data.

Methodology and execution instructions: [Advanced Comparable-Company SOTP Valuation](docs/COMPARABLE_SOTP_ADVANCED.md). The module is integrated into [AGENTS.md](AGENTS.md), [research/valuation/AGENT.md](research/valuation/AGENT.md), and [docs/VALUATION_FRAMEWORK.md](docs/VALUATION_FRAMEWORK.md).

### Historical advanced comparable-company SOTP result (prior run; not used in the current intrinsic estimate)

**Market-data date: 2026-12-07.** The peer pass uses a simplified, consistently structured SOTP Base reconstruction across the selected companies. K is market capitalization divided by peer SOTP Base equity value. The US and Hong Kong cohorts remain separate. These observations are retained here as the prior-run record pending a fresh comparable-company pass against the current primary SOTP.

| Market cohort | Peer sample | Arithmetic mean K | Median K | Interquartile range K | Insilico implied equity value at prior Base (USD m) | Implied value per share (HKD) |
|---|---:|---:|---:|---:|---:|---:|
| US-listed | 6 | 3.15x | 2.12x | 1.65x–2.85x | 3,311 (mean) / 2,224 (median) | 43.06 (mean) / 28.92 (median) |
| Hong Kong-listed | 2 | 2.56x | 2.56x | 2.50x–2.63x | 2,691 | 34.99 |

Peer-level observations (USD billions):

| Cohort | Company | Market capitalization | Peer SOTP Base | K |
|---|---|---:|---:|---:|
| US | Schrödinger (SDGR) | 1.840 | 0.770 | 2.39x |
| US | Recursion (RXRX) | 1.939 | 1.050 | 1.85x |
| US | Absci (ABSI) | 1.870 | 0.210 | 8.90x |
| US | Relay Therapeutics (RLAY) | 4.251 | 1.416 | 3.00x |
| US | Iambic Therapeutics (IAM) | 0.908 | 0.760 | 1.20x |
| US | Generate Biomedicines (GENB) | 1.630 | 1.030 | 1.58x |
| Hong Kong | XtalPi (2228.HK) | 2.581 | 0.982 | 2.63x |
| Hong Kong | METiS TechBio (7666.HK) | 1.069 | 0.428 | 2.50x |

Applying the US median coefficient of **2.12x** to the prior Insilico USD 1,050m Base gave approximately **USD 2.224bn / HK$28.92 per share**. The US interquartile range implied approximately **HK$22.51–38.90 per share**. The raw US arithmetic mean implied HK$43.06, and was strongly affected by Absci's high coefficient.

As an outlier sensitivity, excluding Absci gave a US mean coefficient of **2.00x** and median of **1.85x**, implying approximately **HK$27.35** and **HK$25.22 per share**, respectively. The Hong Kong cohort mean of **2.56x** implied approximately **USD 2.691bn / HK$34.99 per share**. With only two companies, the Hong Kong statistic is descriptive.

Peer SOTP Base figures are analyst estimates reconstructed from public financial, contractual, platform, and pipeline disclosures. The peer pass was deliberately coarse, as authorized for that comparison. Peer values and coefficients are run-specific and must be rebuilt on future runs.
