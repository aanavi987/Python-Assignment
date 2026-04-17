"""
Program: Basic Arithmetic Operations Using Function

"""


# FUNCTION DEFINITION


def cal(num1, num2):
    """
    This function performs basic arithmetic operations
    on two integers and displays the results.

    Parameters:
        num1 (int): First number
        num2 (int): Second number
    """

    # Calculate sum
    add = num1 + num2

    # Calculate difference
    difference = num1 - num2

    # Calculate product
    product = num1 * num2

    # Handle division safely
    if num2 == 0:
        quotient = "Cannot divide by zero"
    else:
        quotient = num1 / num2   # normal division

    # Display results
    print(f"\nSum = {add}")
    print(f"Difference = {difference}")
    print(f"Product = {product}")
    print(f"Quotient = {quotient}")



# INPUT SECTION


num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

print("\n===== RESULTS =====")

# Call function
cal(num1, num2)

