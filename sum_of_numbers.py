#Stefano Tamayo
#CMP-131
#Week 7
#Lab 1
#Sum of Numbers
#10/25/26
number = int(input("Enter a positive integer: "))

while number <= 0:
    print("Invalid input. Please enter a number greater than 0.")
    number = int(input("Enter a positive integer: "))

total_sum = 0

for i in range(1, number + 1):
    total_sum = total_sum + i

print(f"The sum of all integers from 1 through {number} is {total_sum}.")