# Calculator Program
import math

def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Error! Cannot divide by zero!"
def square_root(a):
    if a >= 0:
        return math.sqrt(a)
    else:
        return "Error! Cannot find square root of negative number!"
    
print("   Welcome to My Calculator   ")
while True:
    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (x)")
    print("4. Division (/)")
    print("5. Square Root (√)")

    choice = input("\nEnter your choice (1/2/3/4/5): ")
    print("------------------------------")

    if choice == "5":
        num1 = float(input("Enter the number: "))
        print(f"√{num1} = {square_root(num1)}")
    else:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        if choice == "1":
            print(f"{num1} + {num2} = {add(num1, num2)}")
        elif choice == "2":
            print(f"{num1} - {num2} = {subtract(num1, num2)}")
        elif choice == "3":
            print(f"{num1} x {num2} = {multiply(num1, num2)}")
        elif choice == "4":
            print(f"{num1} / {num2} = {divide(num1, num2)}")
        else:
            print("Invalid choice! Please enter 1, 2, 3, 4 or 5.")

    print("------------------------------")
    print("Thank you for using My Calculator!")
    again = input("Calculate again? (yes/no): ").lower()
    if again != "yes":
        print("\nThank you for using My Calculator! Goodbye!")
        break
