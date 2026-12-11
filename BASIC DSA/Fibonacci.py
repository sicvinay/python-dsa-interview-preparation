"""
Write a program to identify if the number is Fibonacci or not

The Fibonacci sequence is a series of numbers in which each number is the sum of the two preceding numbers.
The sequence starts with: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, ...

Input: 8
Output: 8 is a Fibonacci number.
"""

def fibonacci(num):
    a,b = 0, 1
    while a < num:
        print(a,end=" ")
        a, b = b, a+b
    return a == num

num = 10
print(fibonacci(num))