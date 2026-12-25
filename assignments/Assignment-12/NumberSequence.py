# Write a program which accepts one number and print that many numbers starting from 1.

def NumberSequence(Value):
    if (Value <= 0):
        return False  # Sequence is not defined for non-positive numbers
    sequence = []
    for i in range(1, Value + 1):
        sequence.append(i)
    return sequence

def main():
    No = int(input("Enter a number: "))
    result = NumberSequence(No)
    if (result == False):
        print("Please enter a positive number.")
    else:
        print("The sequence of numbers from 1 to", No, "is:", result)

if __name__ == "__main__":
    main()