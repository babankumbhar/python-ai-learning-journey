# Write a program which accepts one number and prints ist factrors.

def FactorsOfNumber(Value):
    if (Value <= 0):
        return False  # Factors are not defined for non-positive numbers
    factors = []
    for i in range(1, Value + 1):
        if (Value % i == 0):
            factors.append(i)
    return factors

def main():
    No = int(input("Enter a number: "))
    result = FactorsOfNumber(No)
    if (result == False):
        print("Please enter a positive number.")
    else:
        print("The factors of", No, "are:", result)

if __name__ == "__main__":
    main()