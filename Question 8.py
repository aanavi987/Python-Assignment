# 8.	Write a program to compute
# the factorial of a number entered by 
# the user. Ensure the input is a valid 
# positive integer. If the user enters
# anything else, display an error message
# such as “Invalid input! Please enter a positive integer.” 


def factorial(a):
   if a==0 or a==1:
      result=1
      return result
      
   if a>1:
      result=1
      for i in range(2,a+1):
         
         result*=i
      return result
      
num=int(input("Enter the number : "))
print(" ")
print(f"The Factorial of {num} is {factorial(num)}")
print(" ")
