#!/usr/bin/env python3
"""
Merge two or more PDFs cleanly into a single PDF (e.g., combining supporting
documents when an upload portal accepts only one file).

Usage:
    python scripts/merge_pdfs.py --out merged.pdf first.pdf second.pdf [extra.pdf ...]
"""

import argparse
import os
import sys

from pypdf import PdfReader, PdfWriter


def main():
    parser = argparse.ArgumentParser(description="Merge multiple PDFs into one output PDF")
    parser.add_argument("--out", required=True, help="Output merged PDF path")
    parser.add_argument("inputs", nargs="+", help="Input PDF paths in desired page order")
    args = parser.parse_args()

    missing = [p for p in args.inputs if not os.path.isfile(p)]
    if missing:
        print(f"ERROR: Missing input file(s): {missing}", file=sys.stderr)
        sys.exit(1)

    writer = PdfWriter()
    for p in args.inputs:
        reader = PdfReader(p)
        print(f"Adding {p} ({len(reader.pages)} page(s))")
        for page in reader.pages:
            writer.add_page(page)

    out_dir = os.path.dirname(os.path.abspath(args.out))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    with open(args.out, "wb") as f:
        writer.write(f)

    total = len(writer.pages)
    size = os.path.getsize(args.out)
    print(f"Merged PDF saved: {args.out} ({total} page(s), {size:,} bytes)")


if __name__ == "__main__":
    main()
