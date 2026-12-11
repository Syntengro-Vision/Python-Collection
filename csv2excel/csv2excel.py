"""Convert every CSV file in a folder to an Excel (.xlsx) workbook.

Usage:
    python csv2excel.py <input_folder> [-o OUTPUT_FOLDER]

Author: Alejandro (Alex) Cortez, Syntengro Vision
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd


def convert_csv_to_excel(csv_folder: Path, output_folder: Path) -> int:
    """Convert all ``*.csv`` files in ``csv_folder``. Returns the number converted."""
    csv_files = sorted(csv_folder.glob("*.csv"))
    if not csv_files:
        print(f"No CSV files found in: {csv_folder}")
        return 0

    output_folder.mkdir(parents=True, exist_ok=True)
    converted = 0
    for csv_file in csv_files:
        excel_file = output_folder / f"{csv_file.stem}.xlsx"
        try:
            pd.read_csv(csv_file).to_excel(excel_file, index=False)
            print(f"Converted: {csv_file.name} -> {excel_file}")
            converted += 1
        except pd.errors.ParserError as exc:
            print(f"Error parsing {csv_file.name}: {exc}", file=sys.stderr)
        except Exception as exc:  # noqa: BLE001
            print(f"Unexpected error processing {csv_file.name}: {exc}", file=sys.stderr)
    return converted


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Convert every CSV in a folder to .xlsx.")
    parser.add_argument("input_folder", type=Path, help="Folder containing CSV files")
    parser.add_argument("-o", "--output", type=Path, default=Path("excel_output"),
                        help="Output folder (default: ./excel_output)")
    args = parser.parse_args(argv)

    if not args.input_folder.is_dir():
        print(f"Invalid folder path: {args.input_folder}", file=sys.stderr)
        return 1

    count = convert_csv_to_excel(args.input_folder, args.output)
    print(f"Done: {count} file(s) converted.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
