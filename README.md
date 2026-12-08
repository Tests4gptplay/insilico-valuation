# Insilico Medicine (03696.HK) — AI-led Valuation Toolkit

An AI-led valuation research and calculation toolkit for Insilico Medicine. The repository contains domain methodology, research procedures, schemas, and reusable Python calculations. The AI Agent independently discovers and verifies the current company facts and builds each valuation from a clean start.

## Agent execution model

The AI assistant conducting the run is the Agent. It owns research planning, source verification, asset and agreement discovery, assumption formation, valuation-method selection, Python tool orchestration, result review, and the final conclusion. Markdown provides the research and valuation outline; Python provides callable calculations and analytical utilities. Research and calculation can alternate iteratively.

GitHub Actions validates the Python toolkit. It does not independently perform research or generate a current valuation.

## Latest valuation conclusion

**Valuation date: 2026-12-08** · **Currency: USD; HKD per-share values translated at USD/HKD 7.8**

| Scenario | Equity value (USD m) | Implied value per share (HKD) |
|---|---:|---:|
| Bear | 614.3 | 8.00 |
| Base | 1,099.1 | 14.30 |
| Bull | 2,570.9 | 33.46 |

The Base case implies approximately **HK$14.30 per share**, based on approximately **599.387 million fully diluted shares**. The scenario range reflects the risk-adjusted value of remaining signed collaboration rights, retained clinical and early-stage assets, the future collaboration engine, financial resources, and other economic interests. Historical realized revenue is reflected through the valuation-date financial position and working-capital bridge rather than added again as a separate asset.

The latest observed share-price reference used for comparison was **HK$32.24** (2026-12-07 close). The market price was above the Base estimate and close to the Bull-case per-share value. This is a valuation reference, not an input or anchor for future runs.

This section records the completed conclusion only. On each new valuation run, independently reconstruct all current facts, rights, evidence, and assumptions; do not use this table as a starting value. After the new run is complete, replace this section's date, scenario table, and concise description with that run's final conclusion. Keep all research materials and intermediate calculations out of README and the repository.
## Run isolation

No current asset register, valuation assumptions, evidence ledger, benchmark dataset, prior report, or scenario output is pre-filled in this repository. Every run must independently establish the valuation date and reconstruct the company’s financial position, capital structure, clinical and discovery assets, partnered rights, market assumptions, and relevant clinical reference classes from current sources.

Schemas define the structure of temporary runtime records. They do not supply facts or default values. Keep working data and Python input JSON in temporary execution storage. Do not commit research findings, source collections, assumptions, intermediate calculations, or valuation outputs. Deliver the final conclusion in the conversation; persist it only when the user explicitly requests that deliverable.

## Python toolkit

Requires Python 3.10+ and uses the standard library.

Run utility tests with: python -m unittest discover -s tests -v

The calculation engine accepts run-specific inputs through --inputs and --assets; contract records may be supplied through --contracts. Create these files in temporary execution storage for the current run, then invoke src/model.py with explicit paths. Do not restore old repository data as defaults.

Example invocation: python src/model.py --inputs /tmp/run/inputs.json --assets /tmp/run/assets.json --contracts /tmp/run/contracts.json --out /tmp/run/valuation.json

## Repository map

- AGENTS.md — execution architecture, clean-start rules, evidence discipline, and persistence policy.
- research/valuation/AGENT.md — detailed valuation research and analysis procedure.
- research/contracts/AGENT.md — contract and retained-rights research method.
- docs/VALUATION_FRAMEWORK.md — valuation scope and methodology outline.
- docs/COMPARABLE_SOTP_ADVANCED.md — advanced comparable-company SOTP and US/Hong Kong market-pricing methodology.
- schemas/ — temporary clinical-signal and contract-record data contracts.
- src/ — reusable probability and valuation calculation utilities.
- tests/ — calculation utility tests.
- assumptions/, data/, reports/ — explanatory placeholders only; no run data is stored there.

## Valuation methodology

The framework covers current net financial assets and dilution, proprietary clinical-asset rNPV, partnered future rights, PCC/discovery programs, platform economics where separately supportable, scenario construction, and sensitivity analysis. The Agent must establish the current perimeter and evidence independently on each run.

## Advanced valuation: comparable-company SOTP market pricing

The repository also defines an advanced cross-market valuation module. It applies the same SOTP Base methodology independently to selected comparable companies, then calculates each company's market-pricing coefficient:

`K = Public-market equity capitalization / Comparable-company SOTP Base equity value`

The analysis keeps **US-listed and Hong Kong-listed companies in separate cohorts**, reports the arithmetic mean alongside the median and quartiles, and distinguishes AI/platform hybrids from traditional clinical-stage biotech companies where the sample supports that split. The resulting US and Hong Kong coefficients are applied to Insilico's existing SOTP Base as separate market-pricing cross-checks.

This advanced module **does not replace or modify the latest intrinsic SOTP Base or its Bear/Base/Bull conclusion**. Peer research, peer SOTP calculations, and observed coefficients are rebuilt for each authorized run and remain temporary working data.

Methodology and execution instructions: [Advanced Comparable-Company SOTP Valuation](docs/COMPARABLE_SOTP_ADVANCED.md). The module is integrated into [AGENTS.md](AGENTS.md), [research/valuation/AGENT.md](research/valuation/AGENT.md), and [docs/VALUATION_FRAMEWORK.md](docs/VALUATION_FRAMEWORK.md).

### Advanced comparable-company SOTP result (2026-12-08)

**Market-data date: 2026-12-07.** Peer market capitalizations are compared with independently reconstructed peer SOTP Base equity values. The resulting coefficients are calculated as market capitalization divided by peer SOTP Base; they are not revenue multiples and are not fed back into the primary Insilico SOTP.

| Market cohort | Peer sample | Arithmetic mean K | Median K | Interquartile range K | Insilico implied equity value (USD m) | Implied value per share (HKD) |
|---|---:|---:|---:|---:|---:|---:|
| US-listed | 4 | 2.00x | 1.65x | 1.30x–2.35x | 2,199 | 28.60 |
| Hong Kong-listed | 2 | 1.50x | 1.50x | 1.44x–1.56x | 1,649 | 21.45 |

Peer-level observations (USD billions):

| Cohort | Company | Market capitalization | Peer SOTP Base | K |
|---|---|---:|---:|---:|
| US | Schrödinger (SDGR) | 1.84 | 1.30 | 1.42x |
| US | Recursion (RXRX) | 1.94 | 2.00 | 0.97x |
| US | Absci (ABSI) | 1.874 | 0.503 | 3.73x |
| US | Relay Therapeutics (RLAY) | 4.25 | 2.25 | 1.89x |
| Hong Kong | XtalPi (2228.HK) | 2.58 | 1.87 | 1.38x |
| Hong Kong | METiS TechBio (7666.HK) | 1.07 | 0.66 | 1.62x |

Applying the cohort arithmetic means to the existing Insilico SOTP Base of USD 1,099.1m gives the US-market reference of approximately **HK$28.60 per share** and the Hong Kong-market reference of approximately **HK$21.45 per share**. Both use 599.387m fully diluted Insilico shares and USD/HKD 7.8. The primary SOTP Base remains **HK$14.30 per share** and is unchanged.

**Interpretation:** the US mean is materially influenced by Absci's high market-to-SOTP coefficient. Excluding ABSI as a sensitivity, the US mean falls to approximately **1.42x**, implying approximately **HK$20.37 per Insilico share**. The Hong Kong cohort contains only two direct platform peers, so its mean is a descriptive reference rather than a stable market-wide estimate. Peer SOTP values are model estimates reconstructed from public disclosures; clinical rights, contingent contract economics, and platform cash-flow values carry materially greater uncertainty than reported cash, debt, and market capitalization.

The US cohort uses Schrödinger, Recursion, Absci, and Relay. The Hong Kong platform cohort uses XtalPi and METiS TechBio. Ascentage Pharma is not included in the core platform cohort because its commercial-stage product economics differ from the no-approved-product platform peers. Peer research and detailed component work remain run-specific; this section preserves only the final comparison output. The peer market-cap inputs use the published market-data providers' outstanding-share market-cap convention; peer options and RSUs were not fully normalized to one treasury-stock-method diluted-share basis in this run, so the reported K values are basic-market-cap coefficients. Insilico's target per-share conversion continues to use its fully diluted share count.

