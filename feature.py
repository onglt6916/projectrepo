# function to add and return the sum of two integers
def add_two_numbers(a, b):
    return a + b

# Prompt user for 2 integers input
num1 = int(input("Enter the first integer: "))
num2 = int(input("Enter the second integer: "))

# Call the function and display the result
result = add_two_numbers(num1, num2)
print("The sum of the 2 integers entered is:", result)
