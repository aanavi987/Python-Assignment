"""
Program: Count Occurrences of Numbers in a List

"""


# FUNCTION DEFINITION


def count_occurrences(numbers):
    """
    This function counts how many times each number occurs in a list.

    Parameter:
        numbers (list): List of integers

    Returns:
        dict: Dictionary with number as key and frequency as value
    """

    # Dictionary to store frequency
    result = {}

    # Loop through each number in list
    for num in numbers:
        if num in result:
            result[num] += 1   # Increase count if already exists
        else:
            result[num] = 1    # Initialize count

    return result



# TEST CASE 1


list1 = [1, 2, 2, 3, 1, 4]
print("List 1:", list1)
print("Output:", count_occurrences(list1))


# TEST CASE 2


list2 = [5, 5, 5, 6, 7, 6]
print("\nList 2:", list2)
print("Output:", count_occurrences(list2))


# TEST CASE 3


list3 = [10, 20, 10, 30, 20, 10]
print("\nList 3:", list3)
print("Output:", count_occurrences(list3))
