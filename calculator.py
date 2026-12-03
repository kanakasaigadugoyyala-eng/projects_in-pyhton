import math

def calculator():
    while True:
        print("\n===== PYTHON ADVANCED CALCULATOR =====")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Modulus (%)")
        print("6. Power (**)")
        print("7. Floor Division (//)")
        print("8. Square Root")
        print("9. Square")
        print("10. Cube")
        print("11. Percentage")
        print("12. Factorial")
        print("13. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "13":
            print("Thank you for using calculator!")
            break

        try:
            if choice in ["8", "9", "10", "12"]:
                num = float(input("Enter a number: "))

                if choice == "8":
                    if num >= 0:
                        print("Square Root:", math.sqrt(num))
                    else:
                        print("Cannot calculate square root of a negative number")

                elif choice == "9":
                    print("Square:", num ** 2)

                elif choice == "10":
                    print("Cube:", num ** 3)

                elif choice == "12":
                    if num >= 0 and num.is_integer():
                        print("Factorial:", math.factorial(int(num)))
                    else:
                        print("Enter a non-negative integer")

            elif choice == "11":
                num = float(input("Enter number: "))
                percent = float(input("Enter percentage: "))
                print("Percentage:", num * percent / 100)

            elif choice in ["1", "2", "3", "4", "5", "6", "7"]:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if choice == "1":
                    print("Result:", a + b)

                elif choice == "2":
                    print("Result:", a - b)

                elif choice == "3":
                    print("Result:", a * b)

                elif choice == "4":
                    if b != 0:
                        print("Result:", a / b)
                    else:
                        print("Cannot divide by zero!")

                elif choice == "5":
                    if b != 0:
                        print("Result:", a % b)
                    else:
                        print("Cannot divide by zero!")

                elif choice == "6":
                    print("Result:", a ** b)

                elif choice == "7":
                    if b != 0:
                        print("Result:", a // b)
                    else:
                        print("Cannot divide by zero!")

            else:
                print("Invalid choice! Select 1 to 13.")

        except ValueError:
            print("Invalid input! Please enter numbers.")

calculator()
