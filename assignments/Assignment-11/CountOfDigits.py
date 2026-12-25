# Write a program which accepts one number and prints count of digits in that number.
def CountOfDigits(Value):
    if (Value < 0):
      #  Value = abs(Value)  # Make the number positive for counting digits
        Value = -Value  # Make the number positive for counting digits
    count = 0
    if (Value == 0):
        return 1  # Zero has one digit
    while (Value > 0):
        Value = Value // 10  # // – Floor division (removes the last digit when dividing an integer by 10).
        count = count + 1
    return count

def main():
    No = int(input("Enter a number: "))
    result = CountOfDigits(No)
    print("The count of digits in", No, "is:", result)

if __name__ == "__main__":
    main()
