
# Command-Line Unit Converter

# Length Conversion Functions
def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles * 1.60934


# Weight Conversion Functions
def kg_to_pounds(kg):
    return kg * 2.20462

def pounds_to_kg(pounds):
    return pounds * 0.453592


# Temperature Conversion Functions
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9


# Main Program
while True:

    print("\n===== UNIT CONVERTER =====")
    print("1. Length Conversion")
    print("2. Weight Conversion")
    print("3. Temperature Conversion")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ").strip()

    if choice == "":
        print("Input cannot be empty!")
        continue

    if choice == "4":
        print("Thank you for using Unit Converter!")
        break

    if choice not in ["1", "2", "3"]:
        print("Invalid menu choice! Please select 1 to 4.")
        continue

    print("\nSelect Conversion:")

    if choice == "1":
        print("1. Kilometers to Miles")
        print("2. Miles to Kilometers")

    elif choice == "2":
        print("1. Kilograms to Pounds")
        print("2. Pounds to Kilograms")

    elif choice == "3":
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")

    sub_choice = input("Enter conversion choice (1 or 2): ").strip()

    if sub_choice not in ["1", "2"]:
        print("Invalid conversion choice!")
        continue

    value = input("Enter the value: ").strip()

    try:
        if value == "":
            print("Input cannot be empty!")
            continue

        number = float(value)

    except ValueError:
        print("Invalid input! Please enter numbers only.")
        continue

    if choice == "1":
        if sub_choice == "1":
            result = km_to_miles(number)
            print(f"{number} km = {result:.2f} miles")
        else:
            result = miles_to_km(number)
            print(f"{number} miles = {result:.2f} km")

    elif choice == "2":
        if sub_choice == "1":
            result = kg_to_pounds(number)
            print(f"{number} kg = {result:.2f} pounds")
        else:
            result = pounds_to_kg(number)
            print(f"{number} pounds = {result:.2f} kg")

    elif choice == "3":
        if sub_choice == "1":
            result = celsius_to_fahrenheit(number)
            print(f"{number} Celsius = {result:.2f} Fahrenheit")
        else:
            result = fahrenheit_to_celsius(number)
            print(f"{number} Fahrenheit = {result:.2f} Celsius")
