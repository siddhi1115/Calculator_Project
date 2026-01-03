
# calculator_module.py

PI = 3.14159
E = 2.71828

calculator_name = "Custom Calculator Module"

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero"
    return a / b

def floor_division(a, b):
    if b == 0:
        return "Error! Division by zero"
    return a // b

def modulus(a, b):
    if b == 0:
        return "Error! Modulus by zero"
    return a % b

def power(a, b):
    return a ** b

def square_root(a):
    if a < 0:
        return "Error! Negative number"
    return a ** 0.5

def percentage(a, b):
    return (a / 100) * b

def area_of_circle(radius):
    return PI * radius * radius

def circumference_of_circle(radius):
    return 2 * PI * radius

def exponential(x):
    return E ** x
