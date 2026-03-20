# 9.	Write a menu-driven program that
# repeatedly asks the user for numbers and 
# computes the separate sums of positive and
# negative numbers. Continue until the user chooses 
# to exit the program

positive_sum=0
negative_sum=0

while True:
   print("\n Menu")
   print(" ")
   print("1.Type A to exit")
   print(" ")
   print("2.Enter the number you want.")
   print(" ")
   choice=(input("Enter the choice: "))
   print(" ")
   if choice=="A" or choice=="a":
        break
   num=int(input("Enter the number: "))
   print(" ")

   if num>0:
        positive_sum+=num
        print(f"Positive sum is: {positive_sum}")
        print(" ")
   elif num<0:
        negative_sum+=num
        print(f"Negative sum is: {negative_sum} ")
        print(" ")
   else:
        print("Input number is Zero(0)")

   if choice=="A" or choice=="a":
            break
        

        

















# while True:
#     num=int(input("Enter the first number: "))
    

#     if num>0:
#         positive_sum+=num
#         print(f"Positive sum is: {positive_sum}")
#         print(" ")
#     elif num<0:
#         negative_sum+=num
#         print(f"Negative sum is: {negative_sum} ")
#         print(" ")

    
    
#     print("a to continue and b to exit out of th loop: ")
#     print(" ")

#     choice=(input("Enter the choice : "))

#     if choice=="b":
#             break