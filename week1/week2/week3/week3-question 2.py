"""
Program: Append Student Records to CSV File

Description:
This program takes student details from the user and appends
them to an existing file named 'records.csv'.

The fields included are:
    - student_name
    - roll_no
    - program
    - year
    - group
"""

import csv  # Import csv module


# OPEN FILE IN APPEND MODE


with open("records.csv", "a", newline="") as file:
    writer = csv.writer(file)

    
    # INPUT SECTION
    

    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    program = input("Enter program: ")
    year = input("Enter year: ")
    group = input("Enter group: ")

    
    # WRITE DATA TO FILE
    

    writer.writerow([name, roll, program, year, group])

    print("\nRecord added successfully!")