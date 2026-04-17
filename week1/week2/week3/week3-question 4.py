"""
Program: Copy File Content with Exception Handling

Description:
This program copies content from one file to another.
The user provides both source and destination file names.

It handles the following exceptions:
    - FileNotFoundError: If source file does not exist
    - FileExistsError: If destination file already exists (optional check)
"""


# FILE COPYING PROCESS


try:
    # Take file names from user
    src = input("Enter source file name: ")
    dest = input("Enter destination file name: ")

    # Open source file in read mode and destination in write mode
    with open(src, "r") as f1, open(dest, "w") as f2:
        content = f1.read()   # read data from source
        f2.write(content)     # write data to destination

    print("\nFile copied successfully!")


# EXCEPTION HANDLING


except FileNotFoundError:
    print("Error: Source file does not exist.")

except FileExistsError:
    print("Error: Destination file already exists.")