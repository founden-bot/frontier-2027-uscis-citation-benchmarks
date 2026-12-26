# Paper Citation Benchmarks by Field and Publication Year (2027 Edition)

Open CC BY 4.0 dataset of the citation counts a scholarly article (or computer science conference paper) needs to reach the **median (50%)**, **top 25%**, **top 10%**, **top 5%**, and **top 1%** of its OpenAlex field or subfield for each publication year from **2016 to 2025**.

- **Coverage:** 26 fields and 117 subfields (OpenAlex topic hierarchy), read on 25 December 2026.
- **Methodology:** Every work OpenAlex files under a field or subfield for a publication year is ordered most-cited first (including uncited works). Each percentile cutoff is the citation count at the exact rank (`floor(papers * share)`), with a direct OpenAlex verification query URL for every row.
- **Archival DOI (Zenodo):** https://doi.org/10.5281/zenodo.25646874
- **License:** CC BY 4.0 (Attribution: Frontier, https://frontierresearch.co/citation-benchmarks).

## Files included

- `paper-citation-benchmarks-2027.csv`: Full flat table across all fields, subfields, years, and document types.
- `paper-citation-benchmarks-2027.json`: Machine-readable JSON with metadata, methodology, and OpenAlex verification URLs.
- `paper-citation-benchmarks-2027.md`: Compact plain-text Markdown summary of all tables for direct reading and AI retrieval.
- `lookup_paper_percentile.py`: Zero-dependency Python 3 CLI to look up any field, publication year, and citation count locally.

## Quick usage

```bash
python3 lookup_paper_percentile.py --field "Artificial Intelligence" --year 2022 --citations 45
```

## Live interactive tools and related datasets

- Interactive paper citation percentile calculator and per-field tables: https://frontierresearch.co/citation-benchmarks
- Free single-paper FWCI, percentile, and retraction check (DOI or title): https://frontierresearch.co/check
- Free co-author-excluded independent citation check (ORCID iD or name): https://frontierresearch.co/check/citations
- Companion dataset (h-index percentiles by field and career stage, 249 subfields, DOI 10.5281/zenodo.25645435): https://frontierresearch.co/citation-percentiles-2027
- Grant impact dossiers (NSF, NIH, ERC, DORA-compliant): https://frontierresearch.co/grant-impact
- Tenure and promotion dossiers: https://frontierresearch.co/tenure-dossier
- Sample citation dossier (no sign-up): https://frontierresearch.co/eb1a-niw-citations/sample
- Multi-dossier packs and institutional plans: https://frontierresearch.co/packs and https://frontierresearch.co/subscriptions
- Open unauthenticated remote MCP server: https://frontierresearch.co/api/mcp
