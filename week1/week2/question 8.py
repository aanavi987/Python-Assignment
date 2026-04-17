"""
Program: Remove Duplicates and Sort a List

"""


# INPUT SECTION


# Taking input from user as space-separated numbers
numbers = list(map(int, input("Enter numbers separated by space: ").split()))


# PROCESSING


# Remove duplicates using set and sort in ascending order
new_list = sorted(set(numbers))


# OUTPUT SECTION


print("\n===== RESULT =====")
print("List after removing duplicates and sorting:")
print(new_list)