"""
Program: Factorial of a Number

"""


# FUNCTION DEFINITION


def factorial(a):
    # If number is 0 or 1, factorial is 1
    if a == 0 or a == 1:
        return 1

    # Calculate factorial using loop
    result = 1
    for i in range(2, a + 1):
        result *= i

    return result



# INPUT SECTION


num = int(input("Enter the number: "))
print()


# VALIDATION + OUTPUT


# Check if input is negative
if num < 0:
    print("Invalid input! Please enter a positive integer.")
else:
    print(f"The factorial of {num} is {factorial(num)}")
