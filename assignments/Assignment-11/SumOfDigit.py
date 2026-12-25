# Write a program which accepts one number and prints sum of digits in that number.
def SumOfDigits(Value):
    if (Value < 0):
        Value = -Value  # Make the number positive for summing digits
    sum_digits = 0
    while (Value > 0):
        sum_digits = sum_digits + Value % 10  # Add the last digit to sum
        Value = Value // 10  # Remove the last digit
    return sum_digits

def main():
    No = int(input("Enter a number: "))
    result = SumOfDigits(No)
    print("The sum of digits in", No, "is:", result)

if __name__ == "__main__":
    main()
