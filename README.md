# SWYNEX Embedded Systems Internship — Task 1

## What this submission does
This is a software-only simulated sensor monitor. It reads the internship's supplied practice CSV and checks the interface fields. No Arduino or physical sensor connections are needed for this task as described in the Task Brief and Learning Guide.

## Files
- `sensor_monitor.py` — Python validation program
- `interface_spec.md` — draft interface specification and assumptions
- `validation_template_filled.csv` — three documented validation scenarios (synthetic where stated)

## How to run
1. Put `sensor_monitor.py` in the same folder as the original downloaded `practice-data.csv`.
2. Open a terminal/command prompt in that folder.
3. Run:
   `python sensor_monitor.py practice-data.csv`
4. The program creates `working_output.csv` and `validation_results.csv`.

Keep the original `practice-data.csv` unchanged. Submit it as the original input/workflow evidence if the internship asks for it.

## Validation scenarios
- T01 Normal input: use SAMPLE-0001 from the supplied data. The reading 42 is numeric and does not exceed threshold 60; expected interface validation PASS.
- T02 Missing or empty input: synthetic case with value blank. Expected FAIL with a missing-value error. Do not overwrite or edit the original supplied file; create a clearly labeled synthetic test copy.
- T03 Constraint violation: use SAMPLE-0003 as shown in the shared screenshot (temperature value 71, threshold 56). Under the documented assumption `value > threshold` means a constraint violation, expected threshold flag YES. Interface fields may still validate PASS because the row is structurally valid.

Observed outcomes should be filled after running tests and capturing screenshots/output. Do not claim tests were run before running them.

## Assumptions and decisions
- CSV is the input interface.
- Field names follow the supplied Data Dictionary exactly.
- sample_id remains text.
- Timestamp should be ISO-8601 with timezone.
- Sensor labels allowed by this draft: voltage, current, temperature.
- Status labels allowed by this draft: open, pending, closed.
- The physical units are unspecified by the supplied dictionary. V, A, and °C are only plausible interpretations; confirm with the internship provider.
- `value > threshold` is treated as a threshold exceedance comparison, not a real-world safety verdict.

## Evidence
After running the program, capture:
1. Terminal output showing record count and PASS/FAIL summary.
2. `working_output.csv` showing processed fields.
3. Test outputs for T01, T02, and T03.

## Reproducibility
Use Python 3.9+; no third-party packages required.
