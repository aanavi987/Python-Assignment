"""
Program: Dice Guessing Game

"""

import random  # for random dice value


# GENERATE DICE VALUE


dice = random.randint(1, 6)


# USER INPUT


num = int(input("Enter your guess (1–6): "))


# CHECK CONDITIONS


if num == dice:
    print("\U0001F60A Correct Guess!")

elif abs(dice - num) == 1:
    print("\U0001F610 Close Guess!")

else:
    print("\U0001F622 Wrong Guess!")

# (Optional) Show actual dice value
print(f"The dice value was: {dice}")

