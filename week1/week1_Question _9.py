"""
Program: Sum of Positive and Negative Numbers (Menu Driven)

"""


# INITIALIZATION


positive_sum = 0   # stores sum of positive numbers
negative_sum = 0   # stores sum of negative numbers


# MENU LOOP


while True:

    # Display menu
    print("\n===== MENU =====")
    print("Enter a number to add to sums")
    print("OR type 'A' to exit")

    # Take user choice
    choice = input("Enter your choice: ")

    # Exit condition
    if choice == "A" or choice == "a":
        print("\nProgram exited.")
        break

    # Convert input to integer
    num = int(choice)

    
    # SUM CALCULATION
    

    if num > 0:
        positive_sum += num
        print(f"Positive sum = {positive_sum}")

    elif num < 0:
        negative_sum += num
        print(f"Negative sum = {negative_sum}")

    else:
        print("Input number is Zero (0)")


# FINAL OUTPUT


print("\n===== FINAL RESULT =====")
print(f"Total Positive Sum = {positive_sum}")
print(f"Total Negative Sum = {negative_sum}")
        

        

















