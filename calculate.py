def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\nChoose Operation:")
print("+ : Addition")
print("- : Subtraction")
print("* : Multiplication")
print("/ : Division")

operation = input("Enter operation (+, -, *, /): ")

match operation:
    case "+":
        print("Result:", add(num1, num2))
    case "-":
        print("Result:", subtract(num1, num2))
    case "*":
        print("Result:", multiply(num1, num2))
    case "/":
        print("Result:", divide(num1, num2))
    case _:
        print("Invalid operation. Please choose +, -, *, or /.")