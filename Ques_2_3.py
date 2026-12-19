# Name: Aastha Jha
# Roll Number: 10020
# Unit: 2
# Question Number: 2.3

import math

history = []

class NegativeSqrtError(Exception):
    pass


def calculator():
    try:
        print("\n--- Scientific Calculator ---")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Logarithm")
        print("8. Sine")
        print("9. Cosine")

        choice = int(input("Enter your choice: "))

        if choice in [1, 2, 3, 4, 5]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                result = a + b
            elif choice == 2:
                result = a - b
            elif choice == 3:
                result = a * b
            elif choice == 4:
                result = a / b
            else:
                result = a ** b

        elif choice == 6:
            a = float(input("Enter number: "))
            if a < 0:
                raise NegativeSqrtError("Negative number not allowed!")
            result = math.sqrt(a)

        elif choice == 7:
            a = float(input("Enter number: "))
            result = math.log(a)

        elif choice == 8:
            a = float(input("Enter angle in degrees: "))
            result = math.sin(math.radians(a))

        elif choice == 9:
            a = float(input("Enter angle in degrees: "))
            result = math.cos(math.radians(a))

        else:
            print("Invalid choice!")
            return

        print("Result:", result)
        history.append(result)

    except ValueError:
        print("Please enter a valid number.")

    except ZeroDivisionError:
        print("Cannot divide by zero.")

    except NegativeSqrtError as e:
        print(e)

    except (OverflowError, ValueError) as e:
        print("Math error:", e)

    else:
        print("Calculation completed successfully.")

    finally:
        print("Calculator operation finished.")


calculator()

print("\nCalculation History:", history)