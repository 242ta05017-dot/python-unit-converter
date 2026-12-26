
# Python Unit Converter

## Description

A command-line Python application that converts units
between length, weight and temperature.

## Supported Conversions

### Length
- Kilometer (km)
- Meter (m)
- Centimeter (cm)
- Inch (inch)

### Weight
- Kilogram (kg)
- Gram (g)
- Pound (lb)

### Temperature
- Celsius (C)
- Fahrenheit (F)
- Kelvin (K)

## Features

- Interactive menu
- Handles invalid numerical input
- Handles unknown units
- Prevents temperatures below absolute zero
- Allows repeated conversions
- Includes automated unit tests

## Requirements

- Python 3
- pytest

## How to Run

Run the application:

python converter.py

Run tests:

python -m pytest -v

## Sample Session

Enter your choice: 3
Enter value: 100
Convert from unit: C
Convert to unit: F

Result: 100.0 C = 212.0000 F

## Project Files

- converter.py
- test_converter.py
- README.md
