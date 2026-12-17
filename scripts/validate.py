import csv
import sys
from pathlib import Path

EXPECTED_HEADERS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version",
]

def validate_csv(file_path):
    path = Path(file_path)

    if not path.exists():
        print(f"FAIL: File not found: {file_path}")
        return False

    if path.stat().st_size == 0:
        print("FAIL: Input file is empty.")
        return False

    try:
        with path.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != EXPECTED_HEADERS:
                print("FAIL: CSV headers do not match expected columns.")
                return False

            rows = list(reader)

    except (UnicodeDecodeError, csv.Error) as error:
        print(f"FAIL: Could not read CSV: {error}")
        return False

    if not rows:
        print("FAIL: CSV contains no data records.")
        return False

    seen_ids = set()

    for line_number, row in enumerate(rows, start=2):
        for field in EXPECTED_HEADERS:
            if row[field] is None or not row[field].strip():
                print(f"FAIL: Missing value in {field} at line {line_number}.")
                return False

        run_id = row["run_id"]

        if run_id in seen_ids:
            print(f"FAIL: Duplicate run_id {run_id} at line {line_number}.")
            return False

        seen_ids.add(run_id)

        try:
            duration = int(row["duration_seconds"])
        except ValueError:
            print(f"FAIL: duration_seconds must be an integer at line {line_number}.")
            return False

        if duration < 0:
            print(f"FAIL: duration_seconds cannot be negative at line {line_number}.")
            return False

    print(f"PASS: Valid CSV. Records checked: {len(rows)}")
    return True


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/validate.py <csv-file>")
        sys.exit(2)

    sys.exit(0 if validate_csv(sys.argv[1]) else 1)
