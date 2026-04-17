"""
Program: Read and Display Student Records from CSV File

Description:
This program reads a file named 'records.csv' and displays
student details such as:
    - student_name
    - roll_no
    - program
    - year
    - group
"""

import csv  # Import csv module


# OPEN AND READ FILE


with open("records.csv", "r") as file:
    reader = csv.reader(file)

    print("\n===== STUDENT RECORDS =====\n")

    # Loop through each row
    for row in reader:

        # Skip incomplete rows
        if len(row) < 5:
            continue

        # Extract values
        student_name = row[0]
        roll_no = row[1]
        program = row[2]
        year = row[3]
        group = row[4]

        # Display output
        print(f"Name   : {student_name}")
        print(f"Roll No: {roll_no}")
        print(f"Program: {program}")
        print(f"Year   : {year}")
        print(f"Group  : {group}")
        print("-" * 30)