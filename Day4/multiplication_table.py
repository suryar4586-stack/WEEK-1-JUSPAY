# Day 4 - Program 4: Multiplication Table
# Use a for loop to print the table from 1 to 10.

num = int(input("Enter a number for its multiplication table: "))

print("Multiplication table of", num)
for i in range(1, 11):
    print(num, "x", i, "=", num * i)

