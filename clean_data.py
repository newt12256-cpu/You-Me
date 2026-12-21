import csv
import sys
from pathlib import Path


def clean_csv(input_path: str, output_path: str) -> None:
    """Trim whitespace and drop empty rows from a CSV file."""
    src = Path(input_path)
    if not src.exists():
        raise FileNotFoundError(f"Input file not found: {src}")

    with src.open(mode="r", newline="", encoding="utf-8") as infile:
        reader = csv.reader(infile)
        rows = [
            [cell.strip() for cell in row]
            for row in reader
            if any(cell.strip() for cell in row)
        ]

    with Path(output_path).open(mode="w", newline="", encoding="utf-8") as outfile:
        writer = csv.writer(outfile)
        writer.writerows(rows)

    print(f"Cleaned {len(rows)} rows -> {output_path}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python clean_data.py <input.csv> <output.csv>")
        sys.exit(1)
    clean_csv(sys.argv[1], sys.argv[2])
