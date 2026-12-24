# Write a program which accepts one number and print sum of first N natural numbers

def SumOfNumbers(Value):
    # return (Value * (Value + 1)) // 2
    Sum = 0
    for i in range(1, Value + 1):
        Sum = Sum + i
    return Sum

def main():
    No = int(input("Enter a number: "))
    result = SumOfNumbers(No)
    print("The sum of first", No, "natural numbers is", result)

if __name__ == "__main__":
    main()