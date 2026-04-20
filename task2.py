import math

num = int(input("Enter a number: "))

if num >= 0:
    print(f"Square root: {math.sqrt(num)}")
else:
    print("Number should be positive to calculate the square root.")

if num > 0:
    print(f"Logarithm: {math.log(num)}")
else:
    print("Number should be greater than 0 to calculate the logarithm.")

print(f"Sine: {math.sin(num)}")
