"""
Program: Mathematical Operations on a Single Number 

"""


# INPUT SECTION


# Taking input from user
num = float(input("Enter the number: "))

print("\n===== RESULTS =====\n")


# CUBE

cube = num ** 3
print(f"The cube of {num} = {cube}\n")

# =========================
# CUBE ROOT
# =========================
cube_root = num ** (1/3)
print(f"The cube root of {num} = {cube_root}\n")


# NATURAL LOG APPROXIMATION

# Using limit approximation:
# ln(x) ≈ n * (x^(1/n) - 1), where n is a large number

n = 1000000  # large number for better approximation
n_log = n * (num ** (1/n) - 1)

print(f"The natural logarithm (approx) of {num} = {n_log}\n")


# BASE-2 LOG APPROXIMATION

# log2(x) = ln(x) / ln(2)

base2_log = n_log / (n * (2 ** (1/n) - 1))

print(f"The base-2 logarithm (approx) of {num} = {base2_log}\n")


# POWER OF 6

power = num ** 6
print(f"The number raised to the power of 6 = {power}\n")
