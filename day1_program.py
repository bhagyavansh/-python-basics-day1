def calculator():
    n1 = float(input("Enter 1st number: "))
    n2 = float(input("Enter 2nd number: "))
    operation = input("Enter operation (+, -, *, /, **): ")
    if operation == "+":
        print(n1 + n2)
    elif operation == "-":
        print(n1 - n2)
    elif operation == "*":
        print(n1 * n2)
    elif operation == "/":
        if n2 == 0:
            print("Error: Division by zero")
        else:
            print(n1 / n2)
    elif operation == "**":
        print(n1 ** n2)
    else:
        print("Invalid operator")

def temp_converter():
    temp = float(input("Enter the temperature: "))
    scale = input("Is the temperature in (C)elsius or (F)ahrenheit? ")
    if scale == "C" or scale == "c":
        F = (temp * 9/5) + 32
        print("Temperature in Fahrenheit:", F)
    elif scale == "F" or scale == "f":
        C = (temp - 32) * 5/9
        print("Temperature in Celsius:", C)
    else:
        print("Invalid scale")

print("Choose an option:")
print("1. Calculator")
print("2. Temperature Converter")

choice = int(input("Enter 1 or 2: "))

if choice == 1:
    calculator()
elif choice == 2:
    temp_converter()
else:
    print("Invalid choice")
