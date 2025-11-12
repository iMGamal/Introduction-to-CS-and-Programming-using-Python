"""
Assume you are given a positive integer variable named N.
Write a piece of Python code that prints hello world on separate lines, N times.
You can use either a while loop or a for loop.
"""
# for loop
try:
    N = int(input("Enter any number: "))
    for i in range(N):
        print("hello world")
except:
    print("Invalid - You didn't enter a number")

# while loop
try:
    N = int(input("Enter any number: "))
    while N > 0:
        print("hello world")
        N -= 1
except:
    print("Invalid - You didn't enter a number")