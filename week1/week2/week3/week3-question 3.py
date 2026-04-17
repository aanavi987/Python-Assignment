"""
Program: Perform Arithmetic Operations and Save Results to File

Description:
This program takes a list of integers from the user and performs:
    - Addition
    - Subtraction
    - Multiplication
    - Division

The results are saved into a file named 'results.txt'
along with the current date and time.

The program continues until the user chooses to exit.
Finally, the contents of the file are displayed.
"""

from datetime import datetime  # Import datetime for timestamp


# FILE NAME


filename = "results.txt"


# MAIN LOOP


while True:

    # Take list of integers as input
    nums = list(map(int, input("Enter numbers separated by space: ").split()))

    
    # CALCULATIONS
    

    # Addition
    add = sum(nums)

    # Subtraction (first - rest)
    sub = nums[0] - sum(nums[1:])

    # Multiplication
    mul = 1
    for n in nums:
        mul *= n

    # Division (check for valid case)
    if len(nums) > 1 and nums[1] != 0:
        div = nums[0] / nums[1]
    else:
        div = "Not possible"

    
    # WRITE TO FILE
    

    with open(filename, "a") as f:
        f.write(f"\nDate & Time: {datetime.now()}\n")
        f.write(f"Numbers: {nums}\n")
        f.write(f"Addition: {add}\n")
        f.write(f"Subtraction: {sub}\n")
        f.write(f"Multiplication: {mul}\n")
        f.write(f"Division: {div}\n")
        f.write("-" * 30 + "\n")

    # Ask user to continue
    choice = input("Do you want to continue? (y/n): ")
    if choice.lower() == "n":
        break


# DISPLAY FILE CONTENT


with open(filename, "r") as f:
    print("\n===== FILE CONTENT =====\n")
    print(f.read())