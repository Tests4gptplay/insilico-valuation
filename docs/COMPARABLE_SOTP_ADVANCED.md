# Advanced Comparable-Company SOTP Valuation

## Purpose and relationship to the primary valuation

This module adds a market-calibrated cross-check to the company's intrinsic SOTP valuation. It does not replace, overwrite, re-anchor, or automatically adjust the primary Insilico Bear/Base/Bull SOTP. The primary SOTP remains an independently constructed intrinsic valuation based on current evidence and risk-adjusted economic rights.

The advanced module asks a separate question: after applying the same SOTP Base methodology to comparable listed companies, what multiple of their independently estimated SOTP equity value does each public market assign?

The core company-level coefficient is:

`K_i = Public market equity capitalization_i / Comparable SOTP Base equity value_i`

Use equity market capitalization in the numerator because the denominator is SOTP equity value after cash, debt, leases, convertibles, and other claims. Do not mix enterprise value with an equity-value denominator.

For a peer with a defensible SOTP Base of USD 1,000m and market capitalization of USD 1,500m, K is 1.50x. This is a definition example only, not a company estimate or preset coefficient.

## Comparable-company universe

Discover and refresh the peer universe on every advanced valuation run. Do not hard-code a permanent peer list or assume that every historical peer remains comparable.

Build separate exchange cohorts:

- **US-listed cohort:** AI drug-discovery platforms, computational drug-discovery/software hybrids, platform-led biotech companies, and selected clinical-stage biotech companies with sufficiently observable economic components.
- **Hong Kong-listed cohort:** AI drug-discovery and technology-biopharma platforms, platform/licensing hybrids, and selected clinical-stage biotech companies with sufficiently observable economic components.

Potential discovery candidates may include Schrödinger (SDGR), Recursion Pharmaceuticals (RXRX), Absci (ABSI), Relay Therapeutics (RLAY), Iambic Therapeutics (IAM), Generate Biomedicines (GENB), XtalPi (2228.HK), Metis TechBio (7666.HK), and Ascentage Pharma (6855.HK). These are search candidates, not mandatory inclusions. Verify listing status, current business, reporting period, financial position, asset rights, and available disclosure before inclusion.

Classify each company by economic model, not merely its "AI" label:
1. Software / computational platform revenue.
2. AI-enabled discovery and research collaboration platform.
3. Contract research, service, or technology licensing.
4. Clinical-stage proprietary drug developer.
5. Hybrid platform plus proprietary pipeline.

Keep the exchange cohorts distinct. Within each exchange, report platform/hybrid peers separately from traditional clinical-stage biotech peers where sample size allows. A combined exchange statistic may be reported as a secondary view with transparent cohort weights.

## Apply the same SOTP Base architecture

For every peer, construct a fresh SOTP Base using the same economic definitions and inclusion discipline as the primary Insilico SOTP. Reconcile all components to the peer's own valuation date and public disclosures.

Use the following component map where applicable:

1. Net financial assets and working-capital bridge: unrestricted cash, cash equivalents, deposits, liquid investments, receivables and operating working capital, debt, leases, convertibles, deferred obligations, and other material claims.
2. Existing signed contract rights: remaining retained upfronts, research/service economics, milestones, royalties, profit shares, and obligations, valued from future net cash flows.
3. Independent software/platform business: value only separately identifiable, economically supportable recurring or service cash flows. Distinguish subscriptions, services, compute, research funding, and licensing.
4. Proprietary clinical assets: asset- and indication-level rNPV using current phase, retained rights, matched clinical reference classes, future costs, timing, and commercial economics.
5. Early discovery / PCC portfolio: risk-adjusted option value for identifiable retained programs, with explicit overlap controls.
6. Future collaboration engine: value only incremental future collaboration economics not already represented by signed contract rights, current platform cash flows, or pipeline options.
7. Other material investments, tax assets, corporate liabilities, and economic interests: include only when independently supported and avoid double counting.

A component that does not exist or is not economically material for a peer may be zero. Do not invent a residual platform value to make peer SOTPs look structurally identical. Where disclosure is insufficient, preserve the unknown, use a defensible range if possible, and record the resulting uncertainty in the working analysis.

## Comparable SOTP consistency rules

- Use the same component definitions, valuation conventions, currency basis, and valuation date across peers as far as disclosure permits.
- Rebuild facts from current filings, company and counterparty announcements, trial registries, and other primary sources. Do not copy old peer values or prior coefficients.
- Distinguish recognized revenue, cash collected, receivables, deferred contract liabilities, contracted future payments, and maximum headline deal value.
- Value only the peer's retained contractual economics, net of obligations, cost sharing, and attributable costs.
- Separate software revenue from research/service revenue, milestones, royalties, and other non-recurring collaboration receipts.
- Apply asset-level clinical rNPV only to rights economically retained by the peer. Do not count licensed-out assets as wholly owned pipeline assets.
- Avoid double counting between contract PV, clinical assets, royalty streams, current receivables/cash, platform economics, and future collaboration assumptions.
- Treat corporate overhead and central R&D costs consistently. Where a peer's business cash flows are valued before corporate costs, deduct a supportable corporate-cost burden or clearly reconcile the difference.
- Use fully diluted share counts to calculate market capitalization where appropriate, but do not confuse share dilution with SOTP equity value. Reconcile options, RSUs, convertibles, treasury shares, and other claims from current disclosures.
- Do not use market capitalization, share price, or observed valuation multiples as inputs to a peer's SOTP Base. The market price is used only after the intrinsic peer SOTP is complete.

## Market capitalization and valuation-date alignment

Choose one common market-data date for the US cohort and one common market-data date for the Hong Kong cohort, aligned to the latest available trading session before the analysis cut-off. Record the actual date and closing price source for every security.

Calculate market capitalization consistently:
- Common shares outstanding at the market-data date, adjusted for treasury shares.
- Include in-the-money or otherwise economically issuable options/RSUs under a clearly stated diluted market-cap convention; report basic market capitalization as a cross-check.
- Treat convertible securities consistently: if assumed converted, include the resulting shares and remove the corresponding debt claim; if treated as debt, include the debt in the equity bridge and do not count conversion shares.
- Convert market capitalization and SOTP equity value into a common reporting currency, normally USD, using a sourced FX rate for the valuation date.
- For dual listings, ADRs, or multiple share classes, reconcile the economic share count and avoid counting the same equity twice.

Market capitalization is the numerator. Do not substitute enterprise value. If a peer's share count or market value cannot be reconciled, exclude it from the primary coefficient statistics and show it separately as an incomplete observation.

## Company-level coefficient and exchange statistics

For each peer:

`Peer SOTP Base Equity Value = sum of non-overlapping SOTP components`

`K_i = Market Capitalization_i / Peer SOTP Base Equity Value_i`

Calculate and report separately for US and Hong Kong:
- Arithmetic mean of company-level coefficients: the direct answer to the average market pricing question.
- Median: robust central reference.
- 25th and 75th percentiles: observed dispersion.
- Sample size and included peer names.
- Platform/hybrid subgroup and traditional clinical-stage subgroup statistics where sample size supports them.
- A transparent sensitivity excluding observations with materially incomplete disclosure or non-positive/near-zero SOTP denominators.

Do not silently winsorize, trim, weight, or remove outliers from the headline arithmetic mean. If a trimmed or weighted statistic is useful, show it as an additional statistic with the exact rule and both raw and adjusted results. Do not combine US and Hong Kong coefficients into a single global average before reporting the exchange-specific results.

If the peer sample is small, report the individual coefficients and descriptive statistics without presenting them as a statistically stable market law. Explain sample composition and confidence limits. A missing peer SOTP component is not itself grounds for exclusion if the component is genuinely absent; material disclosure gaps and denominator instability are.

## Apply the market coefficients to Insilico

After the peer SOTPs and exchange statistics are complete, use the already completed Insilico SOTP Base as the target intrinsic equity-value denominator for the cross-check:

`US-implied Insilico equity value = Insilico SOTP Base × K_US`

`HK-implied Insilico equity value = Insilico SOTP Base × K_HK`

Convert the resulting equity values to per-share values using Insilico's freshly verified fully diluted share count and the same currency convention.

Report the arithmetic-mean, median, and interquartile implied values separately. The existing Insilico SOTP Base and its Bear/Base/Bull values remain unchanged. The market coefficient is a separate market-pricing overlay and must not be added to SOTP components or fed back into the primary SOTP assumptions.

If the user later authorizes a revised blended valuation, present the intrinsic SOTP and market-calibrated cross-check as separate components first, explain the weighting methodology and overlap, and obtain the required decision before changing the primary valuation conclusion.

## Required output and review

The advanced analysis should produce, in current-run working storage only:

- Peer universe, exchange, business-model classification, inclusion/exclusion rationale.
- Per-peer dated source map and financial/capital-structure reconciliation.
- Per-peer SOTP Base component bridge, with facts, derived values, assumptions, and unknowns distinguished.
- Per-peer market capitalization calculation and FX conversion.
- Per-peer coefficient K.
- US and Hong Kong arithmetic mean, median, quartiles, sample size, and subgroup statistics.
- Target Insilico implied equity value and per-share cross-checks using the existing SOTP Base.
- Sensitivities to uncertain peer SOTP components, share counts, FX, and peer inclusion.
- Explicit duplicate-value review and explanation of any incomparable or excluded observations.

The peer working files, company-level asset registers, evidence ledgers, source datasets, SOTP calculations, and coefficient tables are ephemeral run data. Persist methodology in this document; do not commit current peer facts or calculated coefficients as future-run defaults.

## Execution sequence

1. Establish the advanced-analysis valuation date and market-data cut-off.
2. Discover and classify the current US and Hong Kong peer universe.
3. Obtain current primary-source financial statements, agreements, pipeline, rights, and capital structure for each selected peer.
4. Construct each peer's SOTP Base independently, using the same component definitions and double-counting controls as the Insilico primary SOTP.
5. Reconcile each peer's market capitalization from the same-date closing price and share count.
6. Calculate company-level K coefficients.
7. Calculate US and Hong Kong cohort statistics separately.
8. Apply each cohort statistic to the existing Insilico SOTP Base as a separate market-pricing cross-check.
9. Independently challenge peer selection, SOTP consistency, market data, and sensitivity results.
10. Present the cross-check without overwriting or re-anchoring the primary Insilico SOTP.
