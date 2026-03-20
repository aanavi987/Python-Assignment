# 2.	Write a program to take two integer inputs from the user and display the results of the following operations in a clean format: Marks [2*5]
# I. Addition
# II. Multiplication
# III. Division
# IV. Modulus (remainder)
# V. Exponentiation


a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))
print(" ")

add=a+b
print(f"Addition of {a} and {b} = {add}")
print(" ")
mult=a*b
print(f"Multiplication of {a} and {b} = {mult}")
print(" ")

if b==0:
    print("Division and Modulus can not be done by Zero ")
    print("There will be Zero Division Error.")
    print(" ")
else:
    divi=a/b
    modul=a%b
    print(f"Division of {a} and {b} = {divi}")
    print(" ")
    print(f"Modulus of {a} and {b} = {modul}")
    print(" ")

expo=a**b

print(f"Exponentiation of {a} and {b} = {expo}")
print(" ")