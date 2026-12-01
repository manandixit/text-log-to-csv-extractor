# Text Log to CSV Extractor

This is a dependency-free Python script using Regex (`re`), `csv`, and `pathlib` that parses unstructured text logs, extracts key billing and client fields, removes duplicate entries, and outputs a structured CSV file.

Administrative teams and clinics often receive raw system exports, email dumps, or plain-text activity logs mixed with noise lines and inconsistent formatting. I built this utility to extract clean, structured records into a spreadsheet-ready CSV file without manual data entry.

## What it does

* **Extracts structured fields via Regex:** Scans raw `.txt` files to capture reference IDs, dates, client names, email addresses, and billed amounts while ignoring unrelated system noise lines.
* **Normalizes text and numbers:** Standardizes client names to Title Case, converts emails to lowercase, and strips currency symbols and commas from amounts.
* **Removes duplicate references:** Tracks `reference_id` entries across batches so repeat exports are skipped automatically.
* **Zero third-party dependencies:** Runs using only Python's built-in standard library (`re`, `csv`, `pathlib`).

## How to run it

Ensure `sample_raw_logs.txt` is in the same folder as the script, then run:

```bash
python extract_logs.py
```

The script reads `sample_raw_logs.txt` and creates `extracted_records.csv`.

## Example

**Output (`extracted_records.csv`):**
```text
reference_id,log_date,client_name,contact_email,billed_amount
INV-401,2026-05-14,Oakridge Medical Group,billing@oakridgemed.co.uk,450.00
INV-402,2026-05-14,Harbour View Clinic,accounts@harbourclinic.org,1120.50
INV-403,2026-05-15,Thames Valley Associates,admin@thamesvalley.co.uk,315.75
```

I developed this using Python 3.13 on Windows 11.
