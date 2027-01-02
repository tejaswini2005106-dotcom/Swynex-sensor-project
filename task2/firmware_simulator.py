
import csv
from pathlib import Path
from io import StringIO

# Project file locations
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "practice-data (3).csv"
OUTPUT_FILE = Path(__file__).resolve().parent / "simulator_output.csv"
VALIDATION_FILE = Path(__file__).resolve().parent / "validation_results.csv"

REQUIRED_FIELDS = [
    "sample_id",
    "timestamp",
    "sensor",
    "value",
    "threshold",
    "status"
]

ALLOWED_SENSORS = ["voltage", "current", "temperature"]

# Read and validate sensor records
def read_sensor_data(file_object):

    reader = csv.DictReader(file_object)

    if reader.fieldnames is None:
        raise ValueError("Input file is empty.")

    if not all(field in reader.fieldnames for field in REQUIRED_FIELDS):
        raise ValueError("Required columns are missing.")

    records = list(reader)

    if not records:
        raise ValueError("No sensor records found.")

    return records

# Simulate firmware threshold logic
def simulate_firmware(records):

    output_records = []

    for record in records:

        if any(not record[field] for field in REQUIRED_FIELDS):
            raise ValueError("Missing field in sensor record.")

        sensor = record["sensor"].lower()

        if sensor not in ALLOWED_SENSORS:
            raise ValueError("Unknown sensor type.")

        try:
            value = float(record["value"])
            threshold = float(record["threshold"])
        except ValueError:
            raise ValueError("Sensor value or threshold is not numeric.")

        if value < 0 or threshold < 0:
            raise ValueError("Negative values are not allowed.")

        # Threshold state decision
        if value > threshold:
            state = "ALERT"
        else:
            state = "NORMAL"

        new_record = record.copy()
        new_record["threshold_state"] = state

        output_records.append(new_record)

    return output_records

# Save simulated output
def save_output(records):

    if not records:
        raise ValueError("No output records to save.")

    fields = REQUIRED_FIELDS + ["threshold_state"]

    with open(OUTPUT_FILE, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)

# Run three validation cases
def run_validation(records):

    results = []

    # Test 1: Normal input
    try:
        processed = simulate_firmware(records)
        observed = f"Processed {len(processed)} records successfully"
        results.append([
            "T01", "Normal input",
            "All valid records processed",
            observed, "PASS",
            "Normal input processing completed"
        ])
    except ValueError as error:
        results.append([
            "T01", "Normal input",
            "All valid records processed",
            str(error), "FAIL", "See error message"
        ])

    # Test 2: Empty input
    try:
        empty_file = StringIO(
            "sample_id,timestamp,sensor,value,threshold,status\n"
        )
        empty_records = read_sensor_data(empty_file)
        simulate_firmware(empty_records)

        results.append([
            "T02", "Missing or empty input",
            "Empty input should be rejected",
            "Input accepted", "FAIL", "Empty input test"
        ])

    except ValueError as error:
        results.append([
            "T02", "Missing or empty input",
            "Empty input should be rejected",
            str(error), "PASS", "Empty input rejected"
        ])

    # Test 3: Constraint violation
    try:
        invalid_record = [{
            "sample_id": "TEST-001",
            "timestamp": "2026-01-01T08:00:00Z",
            "sensor": "voltage",
            "value": "42",
            "threshold": "-5",
            "status": "open"
        }]

        simulate_firmware(invalid_record)

        results.append([
            "T03", "Constraint violation",
            "Negative threshold should be rejected",
            "Input accepted", "FAIL", "Negative threshold test"
        ])

    except ValueError as error:
        results.append([
            "T03", "Constraint violation",
            "Negative threshold should be rejected",
            str(error), "PASS", "Negative threshold rejected"
        ])

    with open(VALIDATION_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "test_id", "test_case", "expected",
            "observed", "pass_fail", "evidence"
        ])
        writer.writerows(results)

    return results

# Main program
def main():

    try:
        with open(INPUT_FILE, "r", newline="") as file:
            records = read_sensor_data(file)

        output = simulate_firmware(records)
        save_output(output)

        validation = run_validation(records)

        print("Firmware simulation completed!")
        print("Input records:", len(records))
        print("Output file:", OUTPUT_FILE)
        print("Validation file:", VALIDATION_FILE)

        for test in validation:
            print(test[0], "-", test[1], ":", test[4])

    except (ValueError, FileNotFoundError) as error:
        print("Error:", error)

if __name__ == "__main__":
    main()
