"""
Program: NumPy Array Operations

Description:
This program creates a NumPy array and performs basic operations:
    - Sum of all elements
    - Mean (average) value
    - Maximum value
    - Minimum value
"""

import numpy as np  # Import NumPy library


# ARRAY CREATION


# Create a NumPy array
arr = np.array([10, 20, 30, 40, 50])


# ARRAY OPERATIONS


# Calculate sum of elements
print("Sum:", arr.sum())

# Calculate mean (average)
print("Mean:", arr.mean())

# Find maximum value
print("Max:", arr.max())

# Find minimum value
print("Min:", arr.min())