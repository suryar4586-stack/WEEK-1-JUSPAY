# Day 4 - Program 5: Sum of Numbers from 1 to N
# Use a for loop to add every number from 1 up to N.

n = int(input("Enter a positive whole number (N): "))

total = 0
for i in range(1, n + 1):
    total = total + i

print("Sum of numbers from 1 to", n, "is:", total)

