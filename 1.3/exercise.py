# Exercise 1.3: Functions - Parameters and Returns

# Parameters and Returns: Functions can take inputs and output values.

# Exercise: Write a function add_numbers(a, b) that returns their sum
def add_numbers(a, b):
    """
    Function that takes two numbers and returns their sum.
    
    Parameters:
        a: First number
        b: Second number
    
    Returns:
        The sum of a and b
    """
    return a + b


# Test the function
result1 = add_numbers(5, 10)
print(f"add_numbers(5, 10) = {result1}")

result2 = add_numbers(15, 25)
print(f"add_numbers(15, 25) = {result2}")

result3 = add_numbers(-5, 8)
print(f"add_numbers(-5, 8) = {result3}")

# Additional examples with different data types
result4 = add_numbers(3.5, 2.5)
print(f"add_numbers(3.5, 2.5) = {result4}")
