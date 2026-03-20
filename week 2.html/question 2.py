# 2.	Write a program to implement separate functions
# for the following mathematical operations. Each function
#  should take two user inputs as parameters, operate, and return the result. 
# Display the results clearly with proper formatting. Marks [2*5 = 10]
# I. Addition
# II. Multiplication
# III. Division
# IV. Floor Division
# V. Exponentiation

def add(num1,num2):
    add=num1+num2
    
    return add

num1=int(input("Enter the first number: "))
num2=int(input("Enter the second number: "))
b=add(num1,num2)
print(f"Addition = {b}")

def multiply(num1,num2):
    multiply=num1*num2
    
    return multiply

num1=int(input("Enter the number : "))
num2=int(input("Enter the number : "))
b=multiply(num1,num2)
print(f"Multiplication = {b}")

def division(num1,num2):
    if num2==0:
        division="Zero division Error"
    else:
        division=num1/num2
    
    return division
num1=int(input("Enter the number : "))
num2=int(input("Enter the number : "))
b=division(num1,num2)
print(f"Division = {b}")

def floor_division(num1,num2):
    if num2==0:
        floordivision="Zero division Error"
    else:
        floordivision=num1//num2
    
    return floordivision
num1=int(input("Enter the number : "))
num2=int(input("Enter the number : "))
b=floor_division(num1,num2)
print(f"Floor Division = {b}")

def Exponentiation(num1,num2):
    expo=num1**num2
    
    return expo
num1=int(input("Enter the number : "))
num2=int(input("Enter the number : "))
b=Exponentiation(num1,num2)
print(f"Exponentiation = {b}")

