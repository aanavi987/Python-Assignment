# 4.	Write a program to take a single 
# number as input and display: Marks [2*5]
# I. Cube of the number
# II. Cube root of the number
# III. Natural logarithm of the number
# IV. Base-2 logarithm of the number
# V. The number raised to the power of 6

num=int(input("Enter the number: "))
print(" ")
cude=num**3
print(f"The cube of {num} = {cude}")
print(" ")
cube_root=round(num**(1/3),2)
print(f"The cube root of {num} = {cube_root}")
print(" ")
n=100000000
N_log =n *(num**(1/n)-1)
print(f"The Natural log of {num} = {N_log}")

base_2_log =n*(2**(1/n)-1)
base=N_log/base_2_log
print(" ")

print(f"The base 2 logrithim of {num} = {base}")
print(' ')

power=num**6

print(f"The {num} raise to the power of 6 = {power}")
print(" ")
