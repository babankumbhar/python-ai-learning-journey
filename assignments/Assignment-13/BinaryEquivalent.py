# Write a program which accepts one number and prints binary equivalent.

def BinaryEquivalent(Value):
    if (Value < 0):
        return False  # Binary equivalent is not defined for negative numbers
    binary_equivalent = bin(Value)[2:]  # Convert to binary and remove the '0b' prefix
    return binary_equivalent

def main():
    value = int(input("Enter a number: "))
    binary = BinaryEquivalent(value)
    if (binary == False):
        print("Please enter a positive value.")
    else:
        print(f"The binary equivalent of {value} is {binary}.")

if __name__ == "__main__":
    main()