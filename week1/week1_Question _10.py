"""
Program: Number Guessing Game

"""

import random  # Importing random module for number generation


# GENERATE RANDOM NUMBER


computer = random.randint(1, 50)

print("===== NUMBER GUESSING GAME =====\n")

print("Rules:")
print("1. Number is between 1 and 50")
print("2. You have 7 attempts")
print("3. Try to guess the correct number\n")


# GAME LOOP


for i in range(1, 8):  # 7 attempts

    guess = int(input("Enter your guess: "))

    
    # CHECK GUESS
    

    if guess > computer:
        print("Too high!")

    elif guess < computer:
        print("Too low!")

    else:
        print("Congratulations! Your guess is correct")
        break

    # Show remaining attempts
    remaining = 7 - i

    if remaining > 0:
        print(f"Try again! You have {remaining} attempts left.\n")
    else:
        print("\nNo attempts left.")


# FINAL MESSAGE


# If loop ends without correct guess
if guess != computer:
    print("\nBetter luck next time!")

