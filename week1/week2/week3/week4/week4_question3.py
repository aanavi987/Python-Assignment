"""
Program: Random Array Sorting and Reshaping using NumPy

Description:
This program creates an array of random integers using NumPy,
sorts the array, and reshapes it into a valid matrix form (3x4).
"""

import numpy as np  # Import NumPy library

# ARRAY CREATION

# Generate 12 random integers between 1 and 100
arr = np.random.randint(1, 100, 12)

# Sort the array in ascending order
arr.sort()
# RESHAPING

# Reshape 1D array into 3x4 matrix
matrix = arr.reshape(3, 4)

# OUTPUT

print("Sorted and Reshaped Matrix:")
print(matrix)