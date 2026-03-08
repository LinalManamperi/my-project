# Calculator Program
def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
print("   Welcome to My Calculator   ")

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print("\nChoose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")

choice = input("\nEnter your choice (1/2): ")
print("------------------------------")

if choice == "1":
    print(f"{num1} + {num2} = {add(num1, num2)}")
elif choice == "2":
    print(f"{num1} - {num2} = {subtract(num1, num2)}")
else:
    print("Invalid choice!")

print("------------------------------")
print("Thank you for using My Calculator!")
