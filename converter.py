
def convert_length(value, from_unit, to_unit):
    """Convert length between km, m, cm and inch."""

    units = {
        "km": 1000,
        "m": 1,
        "cm": 0.01,
        "inch": 0.0254
    }

    if from_unit not in units or to_unit not in units:
        raise ValueError("Unknown length unit!")

    return value * units[from_unit] / units[to_unit]


def convert_weight(value, from_unit, to_unit):
    """Convert weight between kg, g and lb."""

    units = {
        "kg": 1,
        "g": 0.001,
        "lb": 0.45359237
    }

    if from_unit not in units or to_unit not in units:
        raise ValueError("Unknown weight unit!")

    return value * units[from_unit] / units[to_unit]


def convert_temperature(value, from_unit, to_unit):
    """Convert temperature between Celsius, Fahrenheit and Kelvin."""

    units = ["C", "F", "K"]

    if from_unit not in units or to_unit not in units:
        raise ValueError("Unknown temperature unit!")

    # Convert input to Kelvin
    if from_unit == "C":
        kelvin = value + 273.15
    elif from_unit == "F":
        kelvin = (value - 32) * 5 / 9 + 273.15
    else:
        kelvin = value

    if kelvin < 0:
        raise ValueError("Temperature cannot be below absolute zero!")

    # Convert Kelvin to target unit
    if to_unit == "C":
        return kelvin - 273.15
    elif to_unit == "F":
        return (kelvin - 273.15) * 9 / 5 + 32
    else:
        return kelvin


def main():
    """Run the interactive unit converter."""

    while True:
        print("\n===== UNIT CONVERTER =====")
        print("1. Length")
        print("2. Weight")
        print("3. Temperature")
        print("4. Quit")

        choice = input("Enter your choice: ").strip()

        if choice == "4":
            print("Thank you for using Unit Converter!")
            break

        conversions = {
            "1": ("Length", convert_length),
            "2": ("Weight", convert_weight),
            "3": ("Temperature", convert_temperature)
        }

        if choice not in conversions:
            print("Invalid menu choice. Please try again.")
            continue

        category, converter = conversions[choice]

        while True:
            try:
                value = float(input("Enter value: ").strip())

                if not __import__("math").isfinite(value):
                    raise ValueError("Please enter a finite number.")

                break

            except ValueError:
                print("Invalid value! Please enter a valid number.")

        from_unit = input("Convert from unit: ").strip()
        to_unit = input("Convert to unit: ").strip()

        try:
            result = converter(value, from_unit, to_unit)
            print(f"Result: {value} {from_unit} = {result:.4f} {to_unit}")

        except ValueError as error:
            print(f"Conversion error: {error}")

        again = input("Do you want to convert again? (yes/no): ").strip().lower()

        if again not in ("yes", "y"):
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
