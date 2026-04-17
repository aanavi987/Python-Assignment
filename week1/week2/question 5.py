"""
Program: Reverse Alphabetical Sorting of Student Names

"""


# FUNCTION DEFINITION


def reverse_sort_names(names):
    """
    This function sorts a list of names in reverse alphabetical order.

    Parameter:
        names (list): List of student names

    Returns:
        list: Names sorted from Z to A
    """

    # Sort names in alphabetical order
    names.sort()

    # Reverse the sorted list
    names.reverse()

    return names



# INPUT SECTION


students = []  # empty list to store names

# Number of students
n = int(input("How many students? "))

# Taking names input
for i in range(n):
    name = input(f"Enter name {i+1}: ")
    students.append(name)

print("\n===== RESULT =====\n")


# OUTPUT SECTION


print("Reverse Alphabetical Order:")
print(reverse_sort_names(students))