"""
Program: Armstrong Number Check Using Function

"""


# FUNCTION DEFINITION


def check_armstrong(s):
    """
    This function checks whether a given number (as string)
    is an Armstrong number or not.

    Parameter:
        s (str): number in string format
    """

    # Convert string to integer
    num = int(s)

    # Find number of digits
    n = len(s)

    # Initialize sum
    total = 0

    # Calculate sum of digits raised to power of n
    for digit in s:
        total += int(digit) ** n

    # Check condition
    if total == num:
        print(f"{num} is an Armstrong number.")
    else:
        print(f"{num} is NOT an Armstrong number.")



# INPUT SECTION


number = input("Enter a number: ")


# FUNCTION CALL


check_armstrong(number)