"""
Program: Learner Class Implementation

Description:
This program defines a class named 'Learner' with the following attributes:
    - roll_no
    - full_name
    - address
    - enrollment_year
    - program
    - group

It takes user input to create an object of the class and
displays all the learner details.
"""


# CLASS DEFINITION


class Learner:
    """
    Class representing a student/learner.
    """

    def __init__(self, roll_no, full_name, address, enrollment_year, program, group):
        # Initialize attributes
        self.roll_no = roll_no
        self.full_name = full_name
        self.address = address
        self.enrollment_year = enrollment_year
        self.program = program
        self.group = group

    def display(self):
        """Display learner details in a formatted way."""
        print("\n===== LEARNER DETAILS =====\n")
        print(f"Full Name       : {self.full_name}")
        print(f"Roll Number     : {self.roll_no}")
        print(f"Address         : {self.address}")
        print(f"Enrollment Year : {self.enrollment_year}")
        print(f"Program         : {self.program}")
        print(f"Group           : {self.group}")



# INPUT SECTION


roll_no = input("Enter roll number: ")
full_name = input("Enter full name: ")
address = input("Enter address: ")
enrollment_year = input("Enter enrollment year: ")
program = input("Enter program: ")
group = input("Enter group: ")


# OBJECT CREATION


student = Learner(roll_no, full_name, address, enrollment_year, program, group)


# OUTPUT SECTION


student.display()

