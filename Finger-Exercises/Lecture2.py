"""
Assume you are given a variable named number (has a numerical value).
Write a piece of Python code that prints out one of the following strings:
- positive if the variable number is positive
- negative if the variable number is negative
- zero if the variable number is equal to zero
"""
try:
    number = int(input("Enter a number: "))
    if number > 0:
        print(f"{number} : You entered a positive number")
    elif number < 0:
        print(f"{number} : You entered a negative number")
    elif number == 0:
        print(f"{number} : You entered zero")
except:
    print(f"Invalid - You didn't enter a number")