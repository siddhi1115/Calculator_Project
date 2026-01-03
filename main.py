# main.py


import calculator_module as calc

print("Welcome to", calc.calculator_name)

while True:
    print("\nChoose Operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Floor Division")
    print("6. Modulus")
    print("7. Power")
    print("8. Square Root")
    print("9. Percentage")
    print("10. Area of Circle (PI)")
    print("11. Circumference of Circle (PI)")
    print("12. Exponential (E^x)")
    print("13. Exit")

    choice = int(input("Enter your choice (1-13): "))

    match choice:
        case 1 | 2 | 3 | 4 | 5 | 6 | 7 | 9:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            match choice:
                case 1:
                    result = calc.add(a, b)
                case 2:
                    result = calc.subtract(a, b)
                case 3:
                    result = calc.multiply(a, b)
                case 4:
                    result = calc.divide(a, b)
                case 5:
                    result = calc.floor_division(a, b)
                case 6:
                    result = calc.modulus(a, b)
                case 7:
                    result = calc.power(a, b)
                case 9:
                    result = calc.percentage(a, b)

            print("Result:", result)

        case 8:
            num = float(input("Enter number: "))
            print("Result:", calc.square_root(num))

        case 10:
            r = float(input("Enter radius: "))
            print("Area of Circle:", calc.area_of_circle(r))

        case 11:
            r = float(input("Enter radius: "))
            print("Circumference:", calc.circumference_of_circle(r))

        case 12:
            x = float(input("Enter power value x: "))
            print("Result (e^x):", calc.exponential(x))

        case 13:
            print("Thank you for using the calculator!")
            break

        case _:
            print("Invalid Choice")
