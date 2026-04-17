"""
Program: Sorting and Slicing a List

Description:
This program takes at least 12 numbers from the user,
sorts the list in ascending order, and performs slicing
operations to extract elements from specific index ranges:
    - 3 to 6
    - 6 to 9
    - 4 to 10
"""

# INPUT SECTION

# Take input of numbers from user
nums = list(map(int, input("Enter at least 12 numbers: ").split()))

# PROCESSING

# Sort the list in ascending order
nums.sort()

# OUTPUT SECTION

print("\n===== SORTED LIST =====")
print(nums)

# Slicing operations
print("\nElements from index 3 to 6:", nums[3:6])
print("Elements from index 6 to 9:", nums[6:9])
print("Elements from index 4 to 10:", nums[4:10])