def add(a, b):
    return a + b

#subtraction
def subtract(a, b):
    return a-b

#multiplication
def multiply(a, b):
    return a*b

#division
def divide(a, b):
    if (b == 0):
        print("Error! Division by zero is not allowed.")
    return a/b

def main():
    print("==== Calculator CLI App ====")

    while True:
        print("\nChoose an Operation")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == "5":
            print("Thank you for using Calculator!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("Invalid choice! Please try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input! Please enter numeric values.")
            continue

        if choice == "1":
            result = add(num1, num2)
            operator = "+"
        elif choice == "2":
            result = subtract(num1, num2)
            operator = "-"
        elif choice == "3":
            result = multiply(num1, num2)
            operator = "*"
        elif choice == "4":
            result = divide(num1, num2)
            operator = "/"

        print(f"\nResult: {num1} {operator} {num2} = {result}")

if __name__ == "__main__":
    main()