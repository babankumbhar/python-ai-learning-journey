# Write a lambda function which accepts two numbers and returns Multiplication.

multiply = lambda a, b: a * b

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    result = multiply(No1, No2)
    print("Multiplication of", No1, "and", No2, "is:", result)

if __name__ == "__main__":
    main()