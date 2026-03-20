# 10.	Write a number guessing game in Python
# with a number guessing game in Python:  Marks [ 2 * 5 = 10]
# •	The computer generates a random number between 1 and 50.
# •	The user must guess the number.
# •	After each guess, the program tells
# the user whether the guess is too high, too low, or correct.
# •	The user gets a maximum of 7 attempts.
# •	If the user does not guess correctly
# within the attempts, display “Better luck next time!” 
# and end the game.

print(" This is a number guessing game in Python ")
print(" ")
print(" There are few rules to follow : ")
print("	\n a). The computer generates a random number between 1 and 50. ")
print("\n b). The user must guess the number After each guess, the program tells the user whether the guess is too high, too low, or correct.")
print("\n c). The user gets a maximum of 7 attempts .")
print("\n d). If the user does not guess correctly within the attempts, display “Better luck next time!” and end the game.")

import random

computer=random.randint(1,50)

for i in range(1,8):
    print(" ")
    guess=int(input("Enter the number: "))
    print(" ")

    if guess>computer:
        print(f"Too high{computer}")
        
        print(" ")
        if (7-i)>0:
         print(f"Try again you will get ({7-i}) chance.")
         print(" ")
        else:
         print("Sorry you wont get any more chance.")

        print(" ")
    
    elif guess<computer:
        print("Too low ")
        print(" ")
        
        if (7-i)>0:
         print(f"Try again you will get {7-i} chance.")
         print(" ")
        else:
         print("Sorry you wont get any more chance.")
         print(" ")
    elif guess==computer:
        print("Your guess is right Congratulation!")
        print(" ")
        break
    
    
print("Better luck next time!")

