# This function takes a number as an argument and calculates its factorial
def factorial(num):
    fact = 1
    while num > 1:
        fact = num * fact
        num = num - 1
    return fact

# Taking input
number = input("Enter a number: ")

# Calls the function and prints the output
print(f"Factorial of {number} is: {factorial(int(number))}")