# 1.	Write a program to create a function that 
# accepts two integers and displays their sum, 
# difference, product, quotient values. Marks [10 marks]

def cal(num1,num2):
    add=num1+num2
    
    difference=num1-num2
   
    product=num1*num2
    
    if num2==0:
        quotient="Zero division order"
    else:
        quotient=num1//num2
    print(f"\nSum = {add}\nDifference = {difference}\nProduct = {product}\nQuotient = {quotient}")
    


num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number:"))
print(" ")
cal(num1,num2)

