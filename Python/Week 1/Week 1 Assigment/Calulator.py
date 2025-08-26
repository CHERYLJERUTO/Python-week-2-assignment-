#user input
num1 = float(input("enter first number:"))
num2 = float(input("enter second number:"))
operation = input("Enter operation(+, /, *, -):")

# #calculations
if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "syntax error"

else:
    result = "invalid operation"

# #display result
print(f"{num1} {operation} {num2} = {result}") 

