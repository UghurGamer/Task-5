def numbers(number):
    while True:
        value = input(number)
        if value.isdigit():
            value = int(value)
            if 0 <= value <= 1000:
                return value
            else:
                print("Number must be between 0 and 1000!")
        else:
            print("You must enter a real number!")

def operations():
    while True:
        operator = input("What do you want me to do? (sum/subtract/multiply/divide) - ").lower()

        if operator in ["sum","subtract","multiply","divide"]:
            return operator
        else:
            print("Please write sum, subtract, multiply or divide!")

