# Write a program which accepts one number and print reverse of that number.
def ReverseOfNumber(Value):
    if (Value < 0):
        Value = -Value  # Make the number positive for reversing
    reversed_number = 0
    while (Value > 0):
        reversed_number = reversed_number * 10 + Value % 10  # Append last digit to reversed number
        Value = Value // 10  # Remove the last digit
    return reversed_number

def main():
    No = int(input("Enter a number: "))
    result = ReverseOfNumber(No)
    print("The reverse of", No, "is:", result)

if __name__ == "__main__":
    main()
