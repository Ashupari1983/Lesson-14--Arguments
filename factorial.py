def factorial(x):
    '''Function to find factorial of any value using recursion.'''
    if x == 1 or x == 0:
        return 1
    else:
        return x*factorial(x-1)
print(factorial.__doc__)    
print("The factorial of 4 is",factorial(2))
print("The factorial of 4 is",factorial(5))
print("The factorial of 4 is",factorial(10))