# Day 4 - Program 1: Even or Odd
# A number is even if dividing it by 2 leaves remainder 0.

num = int(input("Enter a whole number: "))

if num % 2 == 0:
    print(num, "is Even")
else:
    print(num, "is Odd")

