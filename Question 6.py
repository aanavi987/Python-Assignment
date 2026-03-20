# 6.	Write a program to display all prime numbers 
# within a user-defined range. Additionally, print
# the count of prime numbers in that range along with
# their sum. Marks [10]

# n=int(input("Enter the range up to which you need prime number: "))
# print("Here are the prime number:")
# sum=0
# for i in range(2,n+1):
#     if i%2!=0 and i%3!=0:
      
#       print(i)
#       sum+=i
# print(f"The sum is {sum}")
     
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

count = 0
total = 0

print("Prime numbers in the range: ")

for num in range(start, end + 1):
    if num > 1:
        for i in range(2, num):
            if num % i == 0:
                break
        else:
            print(num)
            count += 1
            total += num

print("Count of prime numbers:", count)
print("Sum of prime numbers:", total)








