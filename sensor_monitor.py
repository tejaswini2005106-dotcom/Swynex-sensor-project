#!/usr/bin/env python3
"""
SWYNEX Technologies - Embedded Systems Internship Task 1
Simulated Sensor Monitor: CSV interface validation

Run:
    python sensor_monitor.py practice-data.csv

The program preserves the original input and writes:
    working_output.csv
    validation_results.csv
"""
import csv
import sys
from datetime import datetime, timezone

REQUIRED_FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
ALLOWED_SENSORS = {"voltage", "current", "temperature"}
ALLOWED_STATUSES = {"open", "pending", "closed"}

def parse_timestamp(value):
    """Validate ISO-8601 timestamp. A trailing Z is interpreted as UTC."""
    value = value.strip()
    if value.endswith("Z"):
        value = value[:-1] + "+00:00"
    parsed = datetime.fromisoformat(value)
    if parsed.tzinfo is None:
        raise ValueError("timestamp must include timezone")
    return parsed

def validate_record(row):
    errors = []
    # Required text fields
    for field in ("sample_id", "timestamp", "sensor", "status"):
        if not row.get(field, "").strip():
            errors.append(f"{field} is missing")

    sensor = row.get("sensor", "").strip().lower()
    status = row.get("status", "").strip().lower()

    if sensor and sensor not in ALLOWED_SENSORS:
        errors.append(f"unknown sensor type: {sensor}")
    if status and status not in ALLOWED_STATUSES:
        errors.append(f"unknown status: {status}")

    timestamp = row.get("timestamp", "").strip()
    if timestamp:
        try:
            parse_timestamp(timestamp)
        except ValueError as exc:
            errors.append(f"invalid timestamp: {exc}")

    value = None
    threshold = None
    for field in ("value", "threshold"):
        raw = row.get(field, "").strip()
        if not raw:
            errors.append(f"{field} is missing")
            continue
        try:
            number = float(raw)
            if not number == number:  # NaN check
                raise ValueError
            if field == "value":
                value = number
            else:
                threshold = number
        except ValueError:
            errors.append(f"{field} must be numeric")

    threshold_exceeded = ""
    if value is not None and threshold is not None:
        threshold_exceeded = "YES" if value > threshold else "NO"

    return {
        "validation_status": "PASS" if not errors else "FAIL",
        "errors": "; ".join(errors),
        "threshold_exceeded": threshold_exceeded,
    }

def main():
    if len(sys.argv) != 2:
        print("Usage: python sensor_monitor.py <practice-data.csv>")
        sys.exit(2)

    input_path = sys.argv[1]
    with open(input_path, "r", newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames is None:
            print("ERROR: Input CSV has no header.")
            sys.exit(1)

        headers = [name.strip() for name in reader.fieldnames]
        missing_headers = [name for name in REQUIRED_FIELDS if name not in headers]
        if missing_headers:
            print("ERROR: Missing required column(s): " + ", ".join(missing_headers))
            sys.exit(1)

        rows = []
        for raw_row in reader:
            row = {str(k).strip(): (v or "").strip() for k, v in raw_row.items() if k is not None}
            result = validate_record(row)
            output = {field: row.get(field, "") for field in REQUIRED_FIELDS}
            output.update(result)
            rows.append(output)

    output_fields = REQUIRED_FIELDS + ["validation_status", "errors", "threshold_exceeded"]
    with open("working_output.csv", "w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=output_fields)
        writer.writeheader()
        writer.writerows(rows)

    with open("validation_results.csv", "w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"])
        writer.writeheader()
        print(f"Read {len(rows)} record(s) from {input_path}.")
        print("Created working_output.csv")

    print("Created validation_results.csv (template for your three documented tests).")
    passed = sum(r["validation_status"] == "PASS" for r in rows)
    failed = len(rows) - passed
    print(f"Record validation summary: {passed} PASS, {failed} FAIL")
    print("Note: threshold_exceeded is a comparison flag; it is not a safety judgement.")

if __name__ == "__main__":
    main()
