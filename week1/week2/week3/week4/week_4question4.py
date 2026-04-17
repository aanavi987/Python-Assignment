"""
Program: Matrix Operations with Dimension Validation

Description:
This program performs matrix operations using NumPy:
    - Addition
    - Subtraction
    - Multiplication

It first checks if the matrices are compatible.
If dimensions do not match, it raises an error message.
"""

import numpy as np  # Import NumPy library

try:
    
    # MATRIX CREATION
    

    a = np.array([[1, 2], [3, 4]])
    b = np.array([[5, 6], [7, 8]])

    
    # VALIDATION
    

    # Check for addition and subtraction compatibility
    if a.shape != b.shape:
        raise ValueError("Addition/Subtraction not possible: Matrices must have same dimensions.")

    # Perform addition
    print("Addition:\n", a + b)

    # Perform subtraction
    print("Subtraction:\n", a - b)

    
    # MULTIPLICATION CHECK
    

    if a.shape[1] != b.shape[0]:
        raise ValueError("Multiplication not possible: Columns of A must equal rows of B.")

    # Perform multiplication
    print("Multiplication:\n", a.dot(b))


# ERROR HANDLING


except ValueError as e:
    print("Validation Error:", e)

except Exception as e:
    print("Unexpected Error:", e)