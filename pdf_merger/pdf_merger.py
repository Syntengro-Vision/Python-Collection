"""Merge multiple PDF files into a single PDF.

Usage:
    python pdf_merger.py output.pdf input1.pdf input2.pdf [...]

Author: Alejandro (Alex) Cortez, Syntengro Vision
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from pypdf import PdfWriter


def merge_pdfs(pdf_paths: list[Path], output_path: Path) -> bool:
    """Merge ``pdf_paths`` (in order) into ``output_path``. Returns True on success."""
    missing = [p for p in pdf_paths if not p.is_file()]
    if missing:
        for p in missing:
            print(f"Error: PDF file not found: {p}", file=sys.stderr)
        return False

    writer = PdfWriter()
    try:
        for pdf_path in pdf_paths:
            writer.append(str(pdf_path))
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with output_path.open("wb") as fh:
            writer.write(fh)
    except Exception as exc:  # noqa: BLE001 - surface any PDF error to the user
        print(f"Error merging PDFs: {exc}", file=sys.stderr)
        return False
    finally:
        writer.close()
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Merge PDF files in the order given.")
    parser.add_argument("output", type=Path, help="Path of the merged PDF to create")
    parser.add_argument("inputs", type=Path, nargs="+", help="PDF files to merge, in order")
    args = parser.parse_args(argv)

    if merge_pdfs(args.inputs, args.output):
        print(f"Merged {len(args.inputs)} file(s) into {args.output}")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
