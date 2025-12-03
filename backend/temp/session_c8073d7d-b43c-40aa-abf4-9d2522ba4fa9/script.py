# Define variables
num1 = 15
num2 = 5
op = "*"   # Choose between +, -, *, /

# Calculator logic
if op == '+':
    result = num1 + num2
    print("Result:", result)

elif op == '-':
    result = num1 - num2
    print("Result:", result)

elif op == '*':
    result = num1 * num2
    print("Result:", result)

elif op == '/':
    if num2 != 0:
        result = num1 / num2
        print("Result:", result)
    else:
        print("Error: Cannot divide by zero!")

else:
    print("Invalid operator!")
