import math as m

# Taking number as user input
num = int(input("Enter a number: "))

# Printing square root
if num >= 0:
    print(f"Square root: {m.sqrt(num)}")
else:
    print(f"Number should be positive to calculate the square root")

# Printing logarithm
if num > 0:
    print(f"Logarithm: {m.log(num)}")
else:
    print(f"Number should be greater than 0 to calculate the logarithm.")

# Printing sine
print(f"Sine: {m.sin(num)}")
