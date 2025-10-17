# Simple Calculator (Built by: YOUR_NAME_HERE)

def add(a, b):       return a + b
def subtract(a, b):  return a - b
def multiply(a, b):  return a * b
def divide(a, b):
    if b == 0:
        print("Error: cannot divide by zero.")
        return None
    return a / b

print("=== Python Calculator ===")
op = input("Choose +  -  *  / : ").strip()

# get numbers as floats (works for integers too)
a = float(input("First number: "))
b = float(input("Second number: "))

if   op == "+": result = add(a, b)
elif op == "-": result = subtract(a, b)
elif op == "*": result = multiply(a, b)
elif op == "/": result = divide(a, b)
else:
    print("Invalid operation.")
    result = None

if result is not None:
    print("Result:", result)
