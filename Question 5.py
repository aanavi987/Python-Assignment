# 5.	Write a program to input the
#  marks of 6 subjects. Calculate total, 
# average, percentage, and 
# grade according to the rules below: Marks [2*5]
# o	Distinction: 85% or above
# o	First Division: 70% and above
# o	Second Division: 55% and above
# o	Third Division: 45% and above
# o	Fail: Below 45%

a=int(input("Enter the mark of the first subject: "))
print(" ")
b=int(input("Enter the  mark of the second subject: "))
print(" ")
c=int(input("Enter the marks of the third subject: "))
print(" ")
d=int(input("Enter the marks of the fourth  subject: "))
print(" ")
e=int(input("Enter the marks of the fifth subject: "))
print(" ")
f=int(input("Enter the marks of the sixth subject: "))
print(" ")

total=a+b+c+d+e+f
print(f" Total mark = {total}")
print(" ")

average=total/6
print(f" Average mark = {average}")
print(" ")

percentage= (total/600) *100
print(f" Percentage = {percentage}")
print(" ")
if percentage>=85:
    print(" Distinction pass")
    print(" ")
elif percentage>=70:
    print("First Division pass")
    print(" ")
elif percentage>=55:
    print( "Second division pass")
    print(" ")
elif percentage>=45:
    print("Third division pass")
    print(" ")
else:
    print( "Fail ")
    print(" ")









