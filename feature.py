# function to add and return the sum of two numbers
def add_two_numbers(a, b):
    return a + b

# Prompt user for 2 numbers input (decimal places allowed)
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Call the function and display the result
result = add_two_numbers(num1, num2)
print("The sum of the 2 numbers entered is:", result)
