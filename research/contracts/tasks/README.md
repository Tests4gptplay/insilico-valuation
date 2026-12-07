# Contract Research Queue

Research each agreement as a separate task using `AGENT.md`. Store the structured result in `findings/portfolio.json`; preserve one agreement record per distinct legal/economic agreement.

## Initial priority order

1. **Eli Lilly — 2026 global research and licensing collaboration** — US$115m announced upfront and approximately US$2.75bn aggregate potential value; reconcile upfront receipt/recognition and reconstruct program-level rights.
2. **Exelixis — XL309 / ISM3091 (USP1)** — US$80m upfront, US$10m reported milestone received, up to US$900m potential milestones and tiered royalties.
3. **Menarini — MEN2312 / ISM5043 (KAT6)** — US$12m upfront, further milestone reported, disclosed development/regulatory and sales milestone caps, royalty range.
4. **Menarini — MEN2501 / ISM9682 (KIF18A)** — US$20m upfront, US$8m milestone reported, aggregate deal value above US$550m and tiered royalties.
5. **Takeda — 2026 strategic AI drug discovery collaboration** — approximately US$60m combined initiation/near-term payments and milestones; approximately US$600m aggregate potential value plus royalties.
6. **SK Biopharmaceuticals — 2026 neuroimmune discovery collaboration** — up to US$18m upfront/near-term milestones; potential value above US$2.5bn and royalties.
7. **Servier — 2026 oncology R&D collaboration** — US$32m upfront/near-term R&D payments, first milestone achieved, aggregate value above US$888m plus royalties.
8. **Qilu Pharmaceutical — 2026 cardiometabolic collaboration** — aggregate value near US$120m plus royalties.
9. **CMS — CNS collaborations** — deepened collaboration disclosed at RMB1.2bn plus royalties; separate projects and payment waterfall require separation.
10. **Tenacia Biotechnology — 2026 CNS collaboration** — US$94.75m aggregate disclosed value; payment and royalty detail.
11. **Hygtia Therapeutics — ISM8969 co-development** — 50% worldwide rights, up to US$66m upfront/milestones, development responsibility split.
12. **Fosun Pharma — ISM8207/QPCTL and discovery programs** — US$13m upfront, US$15m equity investment, up to US$82m aggregate value; separate financing from operating economics.
13. **TaiGen Biotechnology — ISM4808 Greater China license** — territory, retained economics, milestone and royalty terms.
14. **Sanofi — 2022 target discovery collaboration** — multi-target scope, milestones and royalties; check later program status.
15. **Other historical/regional collaborations** — split distinct agreements and projects where the public evidence supports separate economic rights.

The figures above are the current asset-register disclosures used to prioritize research. They are starting points for reconciliation, not cash-flow estimates or present values.

## Task lifecycle

- Create or update one agreement record with `review_status: "draft"`.
- Add sources and event rows with evidence-backed amount, timing and probability rationale.
- Reconcile payments already received or recognized.
- Review identity, rights, event status, signs, timing, probabilities and duplicate exposure.
- Set `review_status: "reviewed"` only after that review.
- Run the model and tests after reviewed records are added.
- Record open questions rather than filling gaps with unsupported terms.
