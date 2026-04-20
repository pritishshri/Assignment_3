# Defined and initialized the variable to store factorial
fact = 1

# This function takes a number as an argument and calculates its factorial
def factorial(num):
    while num > 1:
        # setting the variable as global to associate it with a value
        global fact
        fact = num * fact
        num = num - 1
    return fact

# Taking input
number = input("Enter a number: ")

# Calls the function and prints the output
print(f"Factorial of {number} is: {factorial(int(number))}")