#!/usr/bin/env python3
"""Look up where a paper's citation count stands in its OpenAlex field or subfield and publication year.

Dataset: Frontier Paper Citation Benchmarks by Field and Publication Year, 2027 Edition
(26 fields, 117 subfields, 2016-2025, CC BY 4.0, counted from OpenAlex).

Usage:
    python3 lookup_paper_percentile.py --field "Artificial Intelligence" --year 2022 --citations 45
"""
import argparse, json, pathlib, sys

DATA_PATH = pathlib.Path(__file__).with_name("paper-citation-benchmarks-2027.json")

def main():
    p = argparse.ArgumentParser(description="Check a paper's citation percentile cutoff by field and publication year.")
    p.add_argument("--field", required=True, help="OpenAlex field or subfield name (case-insensitive substring match)")
    p.add_argument("--year", type=int, required=True, help="Publication year (2016-2025)")
    p.add_argument("--citations", type=int, default=None, help="Optional paper citation count to classify")
    p.add_argument("--type", dest="doc_type", choices=["article", "conference"], default="article", help="Document type (conference available for CS)")
    args = p.parse_args()

    doc = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    rows = doc.get("rows") or []
    needle = args.field.strip().lower()
    matches = [
        r for r in rows
        if needle in str(r.get("name", "")).lower()
        and int(r.get("publication_year", 0)) == args.year
        and r.get("document_type", "article") == args.doc_type
    ]
    if not matches:
        print(f"No match for field={args.field!r}, year={args.year}, type={args.doc_type}", file=sys.stderr)
        sys.exit(1)
    for m in matches[:6]:
        print(f"{m['name']} ({m.get('level')}, {m['publication_year']}, {m['document_type']}, n={m['papers']:,} papers, uncited={m['uncited_papers']:,}):")
        print(
            f"  Median (50%): {m.get('median_citations')} | Top 25%: {m.get('top_25_percent')} | "
            f"Top 10%: {m.get('top_10_percent')} | Top 5%: {m.get('top_5_percent')} | Top 1%: {m.get('top_1_percent')}"
        )
        if args.citations is not None:
            c = args.citations
            band = "below median"
            for label, key in [
                ("Top 1%", "top_1_percent"),
                ("Top 5%", "top_5_percent"),
                ("Top 10%", "top_10_percent"),
                ("Top 25%", "top_25_percent"),
                ("Top 50% (at or above median)", "median_citations"),
            ]:
                v = m.get(key)
                if v is not None and c >= v:
                    band = label
                    break
            print(f"  -> {c} citations stands at: {band}")
        if m.get("openalex_url"):
            print(f"  OpenAlex verification query: {m['openalex_url']}")

if __name__ == "__main__":
    main()
