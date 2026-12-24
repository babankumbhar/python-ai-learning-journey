# Write a program which accepts one number and prints factorial of that number.

def Factorial(Value):
    if Value < 0:
        return "Factorial is not defined for negative numbers."
    elif Value == 0 or Value == 1:
        return 1
    else:
        result = 1
        for i in range(2, Value + 1):
            result = result * i
        return result

def main():
    No = int(input("Enter a number: "))
    result = Factorial(No)
    print("The factorial of", No, "is", result)

if __name__ == "__main__":
    main()