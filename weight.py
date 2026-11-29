# weight converter

weight = float(input("Enter your weight: "))
unit = input("Enter the unit in kilogram or pounds (kg or lb): ").lower()

if unit == "kg":
    converted_weight = weight * 2.20462
    unit = "lb"
elif unit == "lb":
    converted_weight = weight / 2.20462
    unit = "kg"
else:
    print("Invalid unit. Please enter 'kg' or 'lb'.")

print(f"Your weight in {unit} is: {round(converted_weight, 2)}")