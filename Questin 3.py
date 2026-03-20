# Write a program that prompts
# the user to enter a number and 
# determines whether it is positive,
# even, positive odd,
# negative, or negative odd. Marks [2*5]

a=int(input("Enter the number: "))

if a>0 and a%2==0 :
    print("Positive")
    print("positive even ")
elif a>0 and a%2!=0:
    print("Positive")
    print("positive odd")

elif a<0 and a%2==0:
        print("Negative")
        print("Negative even")
elif a<0 and a%2!=0:
        print("Negative")
        print("Negative odd")

else :
      print("The given number is Zero")

