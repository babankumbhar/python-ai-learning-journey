# Write a program which accepts one number and print that many numbers in reverse order.

def NumbersReverse(Value):
    if (Value <= 0):
        return False  # Reverse sequence is not defined for non-positive numbers
    reverse_sequence = []
    for i in range(Value, 0, -1):
        reverse_sequence.append(i)
    return reverse_sequence

def main():
    No = int(input("Enter a number: "))
    result = NumbersReverse(No)
    if (result == False):
        print("Please enter a positive number.")
    else:
        print("The reverse sequence of numbers from", No, "to 1 is:", result)

if __name__ == "__main__":
    main()