import calculator

a = calculator.numbers("Put first number between 0 - 1000: ")
b = calculator.numbers("Put second number between 0 - 1000: ")

operator = calculator.operations()

if operator == "sum":
    print("Result is ", a+b)
elif operator == "subtract":
    print("Result is ", a-b)
elif operator == "multiply":
    print("Result is ", a*b)
elif operator == "divide":
    if b == 0:
        print("The result is unknown or cannot be found!")
    else:
        print("Result is ", a/b)
