# Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.

def ArithmeticOperation(num1, num2):
    addition = num1 + num2
    subtraction = num1 - num2
    multiplication = num1 * num2
    division = None
    if num2 != 0:
        division = num1 / num2
    return addition, subtraction, multiplication, division

def main():
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    addition, subtraction, multiplication, division = ArithmeticOperation(num1, num2)
    
    print("Addition is : ", addition)
    print("Subtraction is : ", subtraction)
    print("Multiplication is : ", multiplication)
    if division is not None:
        print("Division is : ", division)
    else:
        print("Division by zero is not allowed.")

if __name__ == "__main__":
    main()