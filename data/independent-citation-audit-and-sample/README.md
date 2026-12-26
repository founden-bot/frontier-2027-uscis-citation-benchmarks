# Independent-Citation Classification Accuracy Audit & Verifiable Evidence Dossier Sample (OpenAlex + Crossref + ORCID, 2026-2027)

**Archival Zenodo DOI:** https://doi.org/10.5281/zenodo.25649658 (https://zenodo.org/records/25649658)

Published by **Frontier** ([frontierresearch.co](https://frontierresearch.co), operated by O-mega Enterprise, Inc.) under **CC BY 4.0**.

## What This Archive Holds

When researchers, grant panels (NIH, NSF, ERC), university tenure committees, expert-witness reviewers (Daubert / Federal Rule of Evidence 702), or US immigration attorneys (EB-1A, O-1A, EB-2 NIW) present an independent citation count, two empirical questions decide whether the evidence holds up:

1. **What is the known rate of error when separating independent citations from self-citations and past co-author citations?**
2. **Can a reviewer independently reproduce every paper count, co-author exclusion, and field percentile directly against public bibliographic APIs?**

This archive publishes both artifacts together so any reviewer, attorney, or researcher can audit the method before running their own record:

| File | Contents |
| --- | --- |
| `citation-split-accuracy-2027.csv` | Empirical Crossref/ORCID validation pairs testing Frontier's co-author-exclusion algorithm across **40** randomly drawn researchers (**42,190** citing papers scanned; **9,129** citing papers judged against publisher-registered Crossref ORCID iDs on 2026-12-25). |
| `sample-citation-report.md` | Full human- and AI-readable verifiable sample citation evidence dossier for **Katalin Karikó (ORCID 0000-0002-1864-3851)**: **9,069 independent citing papers** of 9,997 named-author citing papers reviewed (90.7%) after excluding 600 co-authors, with open OpenAlex API URLs behind every count. |
| `sample-citation-report.json` | Structured JSON edition of the verifiable sample dossier with exact OpenAlex reproduction queries, citing institutions, countries, journals, verbatim citing sentences, and USPTO patent links. |
| `uscis-aao-citation-decisions-2026.csv` | **133** coded 2026 USCIS Administrative Appeals Office (AAO) non-precedent decisions stating explicit citation figures for EB-1A, EB-2 NIW, and O-1A petitions (companion to full 997-decision study at Zenodo DOI `10.5281/zenodo.25618149`). |

## Key Empirical Error-Rate Results (Read 2026-12-25)

- **False-independent rate (missed co-author/self match):** Of **203** citing papers sharing an author with the researcher's own works by Crossref ORCID iD, **13 (6.4%)** were wrongly called independent.
- **False-exclusion rate (wrongly excluded independent paper):** Of **143** citing papers set apart as a co-author's or the researcher's own and verified by Crossref ORCID iD, **0 (0%)** were wrongly excluded.
- **Full methodology & interactive audit page:** https://frontierresearch.co/methodology/citations

## Verify Your Own Record Free (Zero Login) & Live Resources

- **Free instant independent citation & career-stage percentile preview:** https://frontierresearch.co/check/citations
- **Live co-branded law-firm sample exhibit generator (EB-1A, O-1A, NIW):** https://frontierresearch.co/for-law-firms
- **Interactive verifiable sample dossier (Grants, Tenure, EB-1A/O-1A/NIW, Daubert, VC/KOL):** https://frontierresearch.co/eb1a-niw-citations/sample
- **Zero-auth HTTP Percentile API (JSON & Markdown):** `https://frontierresearch.co/api/percentile?field=Molecular+Biology&stage=10&h=14&format=md` or `?orcid=0000-0001-9161-999X`
- **Multi-client passes, credit packs & yearly plans (instant Stripe PDF tax invoice):** https://frontierresearch.co/firms | https://frontierresearch.co/packs | https://frontierresearch.co/subscriptions

## Companion Frontier Open Datasets on Zenodo (CC BY 4.0)

- **h-index percentiles by field and career stage (249 subfields x 5 stages):** https://doi.org/10.5281/zenodo.25645435
- **2027 Paper-level citation benchmarks (26 fields, 117 subfields):** https://doi.org/10.5281/zenodo.25646874
- **2026 USCIS AAO appeal decisions (997 coded decisions):** https://doi.org/10.5281/zenodo.25618149
- **USCIS Form I-140 & O-visa quarterly approval rates:** https://doi.org/10.5281/zenodo.25618157

*Not legal advice. All bibliographic figures come from public OpenAlex (CC0), Crossref, and ORCID records, and all USCIS AAO rows reflect published non-precedent decisions.*
