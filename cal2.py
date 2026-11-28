# import math

# # radius = float(input("enter the radius of a circle: "))
# #
# # circumference = 2 * math.pi * radius
# # area = math.pi * radius ** 2
# #
# #
# # print(f"The circumference of the circle is: {round(circumference, 2)}")
# # print(f"The area of the circle is: {round(area, 2)}")
# #
# # square root
# a = int(input("enter side a: "))
# b = int(input("enter side b: "))

# # c = math.sqrt(pow(a,2) + pow(b,2))
# c = math.sqrt((a**2) + (b**2))
# print(f"the value of c = {round(c, 2)}")


# python Calculator
Operation = input("Enter operation (+, -, *, /): ")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if Operation == "+":
    result = f"{num1} + {num2} = {num1 + num2}"
    print(result)

elif Operation == "-":
    result = f"{num1} - {num2} = {num1 - num2}"
    print(result)   

elif Operation == "*":
    result = f"{num1} * {num2} = {num1 * num2}"
    print(result)

elif Operation == "/":  
        result = f"{num1} / {num2} = {num1 / num2}"
        print(result)
else:
    print("Invalid operation. Please enter one of +, -, *, or /.")

