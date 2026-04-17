"""
Program: Numbers Divisible by 9 but Not by 6

"""


# PART 1: FIXED RANGE


print("Numbers between 1000 and 2500 divisible by 9 but not by 6:\n")

for i in range(1000, 2501):  # 2500 included
    if i % 9 == 0 and i % 6 != 0:
        print(i)


# PART 2: USER-DEFINED RANGE


print("\n===== USER-DEFINED RANGE =====\n")

# Taking input from user
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

print()

# Validate range
if start > end:
    print(f"Invalid range: {start} > {end}")
else:
    print("Numbers divisible by 9 but not by 6:\n")

    # Loop through user-defined range
    for i in range(start, end + 1):
        if i % 9 == 0 and i % 6 != 0:
            print(i)


