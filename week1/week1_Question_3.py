"""
Program: Number Classification (Positive/Negative and Even/Odd)

"""


# INPUT SECTION


# Taking integer input from user
a = int(input("Enter the number: "))


# CONDITION CHECKING


# Check if number is positive and even
if a > 0 and a % 2 == 0:
    print("Positive")
    print("Positive even")

# Check if number is positive and odd
elif a > 0 and a % 2 != 0:
    print("Positive")
    print("Positive odd")

# Check if number is negative and even
elif a < 0 and a % 2 == 0:
    print("Negative")
    print("Negative even")

# Check if number is negative and odd
elif a < 0 and a % 2 != 0:
    print("Negative")
    print("Negative odd")

# If none of the above, the number is zero
else:
    print("The given number is Zero")

