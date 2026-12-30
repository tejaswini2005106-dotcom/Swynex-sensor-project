# SWYNEX Task 1 — Interface Specification (Draft)

## Project
Simulated Sensor Monitor — Define Interfaces

## Interface
CSV file input to a local validation program, with CSV output.

## Input fields (based on the supplied Data Dictionary)
| Field | Example | Interface type | Meaning / rule |
|---|---|---|---|
| sample_id | SAMPLE-0001 | Text/string | Synthetic identifier; preserve as text |
| timestamp | 2026-01-01T08:00:00Z | ISO-8601 text | Date/time; sample includes UTC `Z` |
| sensor | voltage | Text/string | Fictional sensor category; examples include voltage, current, temperature |
| value | 42 | Numeric | Fictional practice reading; must be present and numeric for validation |
| threshold | 60 | Numeric | Fictional practice comparison value; same unit as `value` by assumption |
| status | open | Text/string | Fictional status label; sample labels open, pending, closed |

## Unit note / assumptions
The supplied Data Dictionary calls `value` and `threshold` fictional practice values and does not specify physical units. The sensor names suggest possible units (voltage: V, current: A, temperature: °C), but these are assumptions only, not source-defined units. The submission should preserve the raw numeric values and label units as unspecified until the internship provider confirms them.

## Processing and output
The Python program checks:
- Required fields are not blank.
- Timestamp parses as ISO-8601 with timezone.
- Sensor label is one of voltage/current/temperature.
- Status label is one of open/pending/closed.
- `value` and `threshold` are numeric.
- Whether `value > threshold` (comparison flag only).

Output: `working_output.csv` includes original fields, validation status, errors, and threshold comparison flag.

## Limitations
- Simulated dataset only; no physical sensor, Arduino, wiring, or real-time communication is involved.
- Threshold comparison is a documented working assumption; it does not infer a sensor safety condition.
- Units are not supplied in the Data Dictionary.
- Missing input is reported, never silently substituted.
