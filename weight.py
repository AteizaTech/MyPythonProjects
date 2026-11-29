# weight converter

weight = float(input("Enter your weight: "))
unit = input("Enter the unit in kilogram or pounds (kg or lb): ").lower()

if unit == "kg":
    converted_weight = weight * 2.20462
    unit = "lb"
    print(f"your weight in {unit} is: {round(converted_weight, 2)}")
elif unit == "lb":
    converted_weight = weight / 2.20462
    unit = "kg"
    print(f"Your weight in {unit} is: {round(converted_weight, 2)}")
else:
    print("Invalid unit. Please enter 'kg' or 'lb'.")

