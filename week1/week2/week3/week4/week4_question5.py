"""
Program: Plot Scatter Graphs from CSV File

Description:
This program reads data from 'health_data.csv' using pandas
and generates scatter plots using matplotlib for the following:
    - Weight vs Height
    - Age vs Weight
    - Height vs Age
    - Gender vs Height
    - Gender vs Weight
"""

import pandas as pd  # For reading CSV file
import matplotlib.pyplot as plt  # For plotting graphs


# LOAD DATA


df = pd.read_csv("health_data.csv")

# Optional: Convert gender to numeric for better plotting
# df['gender'] = df['gender'].map({'Male': 0, 'Female': 1})


# PLOT 1: Weight vs Height


plt.scatter(df['weight'], df['height'])
plt.xlabel("Weight")
plt.ylabel("Height")
plt.title("Weight vs Height")
plt.show()


# PLOT 2: Age vs Weight


plt.scatter(df['age'], df['weight'])
plt.xlabel("Age")
plt.ylabel("Weight")
plt.title("Age vs Weight")
plt.show()


# PLOT 3: Height vs Age


plt.scatter(df['height'], df['age'])
plt.xlabel("Height")
plt.ylabel("Age")
plt.title("Height vs Age")
plt.show()


# PLOT 4: Gender vs Height


plt.scatter(df['gender'], df['height'])
plt.xlabel("Gender")
plt.ylabel("Height")
plt.title("Gender vs Height")
plt.show()


# PLOT 5: Gender vs Weight


plt.scatter(df['gender'], df['weight'])
plt.xlabel("Gender")
plt.ylabel("Weight")
plt.title("Gender vs Weight")
plt.show()