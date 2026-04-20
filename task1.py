
# This function takes a number as an argument and calculates its factorial
def factorial(number):
    if number == 1:
        return 1
    else:
        # using recursive function
        fact= number * factorial(number - 1)
    return fact

# Taking input
number = input("Enter a number: ")

# Calls the function and prints the output
try:
    print(f"Factorial of {number}: {factorial(int(number))}")
except:
    print("Please enter a number.")