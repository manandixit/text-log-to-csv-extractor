import csv
import re
from pathlib import Path

RECORD_PATTERN = re.compile(
    r"Ref:\s*(?P<ref_id>[A-Z0-9-]+)\s*\|\s*"
    r"Date:\s*(?P<date>\d{4}-\d{2}-\d{2})\s*\|\s*"
    r"Client:\s*(?P<client>[^|]+?)\s*\|\s*"
    r"Email:\s*(?P<email>[^\s|]+)\s*\|\s*"
    r"Amount:\s*[£$]?(?P<amount>[\d,]+\.\d{2})",
    re.IGNORECASE,
)


def parse_text_logs(input_path: Path, output_path: Path) -> None:
    """Extract structured records from raw text logs and export them to a clean CSV."""
    raw_text = input_path.read_text(encoding="utf-8")
    seen_refs = set()
    extracted_rows = []
    duplicates_skipped = 0

    for match in RECORD_PATTERN.finditer(raw_text):
        ref_id = match.group("ref_id").strip().upper()

        if ref_id in seen_refs:
            duplicates_skipped += 1
            continue

        seen_refs.add(ref_id)
        client_name = re.sub(r"\s+", " ", match.group("client").strip()).title()
        email = match.group("email").strip().lower()
        clean_amount = f"{float(match.group('amount').replace(',', '')):.2f}"

        extracted_rows.append(
            {
                "reference_id": ref_id,
                "log_date": match.group("date").strip(),
                "client_name": client_name,
                "contact_email": email,
                "billed_amount": clean_amount,
            }
        )

    fieldnames = [
        "reference_id",
        "log_date",
        "client_name",
        "contact_email",
        "billed_amount",
    ]

    with output_path.open(mode="w", encoding="utf-8", newline="") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(extracted_rows)

    print(
        f"Extraction complete! Saved {len(extracted_rows)} unique records to '{output_path}'."
    )
    print(f"Skipped {duplicates_skipped} duplicate record(s).")


if __name__ == "__main__":
    source_file = Path("sample_raw_logs.txt")
    csv_output = Path("extracted_records.csv")

    if source_file.exists():
        parse_text_logs(source_file, csv_output)
    else:
        print(f"Input file '{source_file}' not found.")
