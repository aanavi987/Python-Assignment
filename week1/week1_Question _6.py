"""
Program: Prime Numbers in a Given Range

"""


# INPUT SECTION


# Taking range from user
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))


# INITIALIZATION


count = 0   # To store number of primes
total = 0   # To store sum of primes

print("\nPrime numbers in the range:\n")


# PRIME NUMBER LOGIC


# Loop through each number in the given range
for num in range(start, end + 1):

    # Prime numbers are greater than 1
    if num > 1:

        # Check divisibility from 2 to num-1
        for i in range(2, num):
            if num % i == 0:
                # Not a prime number
                break
        else:
            # This else belongs to the for-loop (no break occurred)
            print(num)

            count += 1   # Increment count
            total += num # Add to sum


# OUTPUT RESULTS


print("\nCount of prime numbers:", count)
print("Sum of prime numbers:", total)








