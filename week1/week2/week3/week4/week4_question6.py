"""
Program: Calculate BMI and Health Status

Description:
This program reads data from 'health_data.csv' using pandas.
It calculates BMI for each record and assigns a health status
based on BMI values.
"""

import pandas as pd  # Import pandas library


# LOAD DATA


# Read CSV file into DataFrame
df = pd.read_csv("health_data.csv")


# BMI CALCULATION


# Calculate BMI using standard formula
df['BMI'] = df['weight'] / (df['height'] ** 2)


# HEALTH STATUS FUNCTION


def health_status(bmi):
    """
    Returns health category based on BMI value.
    """

    if bmi < 18.5:
        return "Underweight"

    elif 18.5 <= bmi <= 24.9:
        return "Healthy range"

    elif 25 <= bmi <= 29.9:
        return "Overweight risk"

    elif 30 <= bmi <= 34.9:
        return "High risk of disease"

    else:
        return "Critical health condition"


# APPLY FUNCTION


df['Health_Status'] = df['BMI'].apply(health_status)


# OUTPUT


print(df)