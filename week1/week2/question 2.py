"""
Program: Mathematical Operations Using Separate Functions

"""

# FUNCTION DEFINITIONS

# Addition function
def add(num1, num2):
    return num1 + num2

# Multiplication function
def multiply(num1, num2):
    return num1 * num2

# Division function (handles zero division)
def division(num1, num2):
    if num2 == 0:
        return "Cannot divide by zero"
    return num1 / num2

# Floor division function (handles zero division)
def floor_division(num1, num2):
    if num2 == 0:
        return "Cannot divide by zero"
    return num1 // num2

# Exponentiation function
def exponentiation(num1, num2):
    return num1 ** num2


# INPUT SECTION

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

print("\n===== RESULTS =====\n")

# OUTPUT SECTION

print(f"Addition = {add(num1, num2)}")
print(f"Multiplication = {multiply(num1, num2)}")
print(f"Division = {division(num1, num2)}")
print(f"Floor Division = {floor_division(num1, num2)}")
print(f"Exponentiation = {exponentiation(num1, num2)}")

