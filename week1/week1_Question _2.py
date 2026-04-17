"""
Program: Basic Arithmetic Operations on Two Integers

It also handles division by zero safely to avoid runtime errors.
"""


# INPUT SECTION


# Taking first integer input from user
a = int(input("Enter the first number: "))

# Taking second integer input from user
b = int(input("Enter the second number: "))

print("\n===== RESULTS =====\n")


# ADDITION

add = a + b
print(f"Addition of {a} and {b} = {add}\n")


# MULTIPLICATION

mult = a * b
print(f"Multiplication of {a} and {b} = {mult}\n")


# DIVISION & MODULUS (SAFE CHECK)

if b == 0:
    print("Division and Modulus cannot be performed because denominator is zero.")
    print("This avoids ZeroDivisionError.\n")
else:
    divi = a / b
    modul = a % b

    print(f"Division of {a} and {b} = {divi}\n")
    print(f"Modulus of {a} and {b} = {modul}\n")


# EXPONENTIATION

expo = a ** b
print(f"Exponentiation of {a} and {b} = {expo}\n")