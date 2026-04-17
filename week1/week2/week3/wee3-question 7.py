"""
Program: Staff Management System with CSV File Handling

Description:
This program defines a Staff class with attributes:
    - emp_id
    - full_name
    - address
    - phone_number
    - marital_status
    - dependents
    - salary

It allows:
    - Creating multiple staff objects
    - Saving data into 'staff.csv'
    - Displaying staff details
    - Handling errors using try/except
"""

import csv  # Import CSV module


# STAFF CLASS


class Staff:
    """
    Class representing a staff member.
    """

    def __init__(self, emp_id, full_name, address, phone_number, marital_status, dependents, salary):
        # Initialize staff attributes
        self.emp_id = emp_id
        self.full_name = full_name
        self.address = address
        self.phone_number = phone_number
        self.marital_status = marital_status
        self.dependents = dependents
        self.salary = salary



# MAIN PROGRAM


staff_list = []  # List to store staff objects

try:
    # Take input for multiple staff members
    for i in range(2):
        print(f"\nEnter details for Staff {i+1}")

        s = Staff(
            input("ID: "),
            input("Full Name: "),
            input("Address: "),
            input("Phone Number: "),
            input("Marital Status: "),
            input("Dependents: "),
            input("Salary: ")
        )

        staff_list.append(s)

    
    # WRITE TO CSV FILE
    

    with open("staff.csv", "w", newline="") as f:
        writer = csv.writer(f)

        for s in staff_list:
            writer.writerow([
                s.emp_id,
                s.full_name,
                s.address,
                s.phone_number,
                s.marital_status,
                s.dependents,
                s.salary
            ])

    
    # DISPLAY STAFF DETAILS
    

    print("\n===== STAFF DETAILS =====\n")

    for s in staff_list:
        print(f"Name   : {s.full_name}")
        print(f"Salary : {s.salary}")
        print("-" * 30)


# ERROR HANDLING


except Exception as e:
    print("Error:", e)