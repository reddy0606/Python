#Recursion
#A function calling itself is call a recursion 
'''There is a to cases 
     1. Base case ----- Terminating from recursion
     2. recursive case ----- Keep on calling itself
EX:- FACTORAL is a mathematical operation written as n!, which means multiplying all positive integers from n down to 1. 
For example, 5! = 5 × 4 × 3 × 2 × 1 = 120.
reursion
5!--->
5 * 4!
5 * 4 * 3!
5 * 4 * 3 * 2!
5 * 4 * 3 * 2 * 1!
'''
def factorial(n):
    if n == 0 or n == 1: # This is this the base case
        return 1           # This is this the base case
    else:                                      # This is the recursive case
        return n * factorial(n-1)              # This is the recursive case 
n = int(input("Enter n-value"))
res = factorial(n)
print(res)