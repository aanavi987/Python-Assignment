# 7.	Write a program to find all 
# numbers between 1000 and 2500 (inclusive)
# that are divisible by 9 but not by 6.
# Extend the program so that the range 
# limits (1000 and 2500) can also be 
# entered by the user. Marks [10]

for i in range(1000,2500):
   if i%9==0 and i%6!=0:
      print(f"The number are:{i}")
      print(" ")

start=int(input("Enter the first number from which range should start: "))
end=int(input("Enter the last number from which range should stop: "))
print(" ")
# for i in range (start,end+1):
if start>(end) :
 print(f"Invalid {start} > {end} ")
else:
 print("The numbers divisible by 9 but not by 6 are : ")
 for i in range (start,end+1):
    if i%9==0 and i%6!=0:
       print(i)


