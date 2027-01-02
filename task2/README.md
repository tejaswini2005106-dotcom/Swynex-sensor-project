
# Task 2 – Simulate Firmware

## Project Overview
This project simulates firmware for a sensor monitoring system using Python.

The program reads sensor data from a CSV file and compares sensor values with their respective thresholds.

## Sensors Used
- Voltage
- Current
- Temperature

## Input Fields
- sample_id
- timestamp
- sensor
- value
- threshold
- status

## Working Principle
1. Read sensor data from the CSV file.
2. Check whether the input data is valid.
3. Compare the sensor value with its threshold.
4. If value is greater than threshold, display ALERT.
5. Otherwise, display NORMAL.
6. Save the processed data into an output CSV file.

## Validation
Three test cases are included:

- T01 – Normal input
- T02 – Missing or empty input
- T03 – Constraint violation

## Tools Used
- Python
- GitHub
- CSV files

## Assumptions and Limitations
- Input data is synthetic practice data.
- Sensor values and thresholds are treated as numerical values.
- Units are not specified in the supplied dataset.
- This is a software simulation; no physical sensors or hardware are connected.

## Expected Output
The simulator generates processed sensor data with an additional threshold state field.
