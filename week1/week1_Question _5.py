"""
Program: Student Marks Analysis and Grade Calculation

"""

# INPUT SECTION

# Taking marks of 6 subjects from user
a = int(input("Enter marks of subject 1: "))
b = int(input("Enter marks of subject 2: "))
c = int(input("Enter marks of subject 3: "))
d = int(input("Enter marks of subject 4: "))
e = int(input("Enter marks of subject 5: "))
f = int(input("Enter marks of subject 6: "))

print("\n===== RESULTS =====\n")

# CALCULATIONS

# Total marks
total = a + b + c + d + e + f
print(f"Total Marks = {total}")

# Round to 2 decimal places
average = round(total / 6, 2)
print(f"Average Marks = {average}")

percentage = round((total / 600) * 100, 2)
print(f"Percentage = {percentage}%\n")

# GRADE CALCULATION

if percentage >= 85:
    print("Grade: Distinction")

elif percentage >= 70:
    print("Grade: First Division")

elif percentage >= 55:
    print("Grade: Second Division")

elif percentage >= 45:
    print("Grade: Third Division")

else:
    print("Grade: Fail")









