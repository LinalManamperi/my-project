# Calculator Program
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
print("   Welcome to My Calculator   ")
while True:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (x)")
    print("4. Division (/)")

    choice = input("\nEnter your choice (1/2): ")
    print("------------------------------")

    if choice == "1":
        print(f"{num1} + {num2} = {add(num1, num2)}")
    elif choice == "2":
        print(f"{num1} - {num2} = {subtract(num1, num2)}")
    elif choice == "3":
        print(f"{num1} x {num2} = {multiply(num1, num2)}")
    elif choice == "4":
        print(f"{num1} / {num2} = {divide(num1, num2)}")
    else:
        print("Invalid choice! Please enter 1, 2, 3 or 4.")

    print("------------------------------")
    print("Thank you for using My Calculator!")
    again = input("Calculate again? (yes/no): ").lower()
    if again != "yes":
        print("\nThank you for using My Calculator! Goodbye!")
        break
