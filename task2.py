import math

try:
    num = int(input("Enter a number: "))

    print(f"Square root: {math.sqrt(num)}")
    print(f"Logarithm: {math.log(num)}")
    print(f"Sine: {math.sin(num)}")
except:
    print("Please enter a positive number")
