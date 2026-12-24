# Write a program which accepts one number and print cube of that number.

def Cube(Value):
    return Value * Value * Value

def main():
    No = int(input("Enter a number: "))
    result = Cube(No)
    print("The cube of", No, "is", result)

if __name__ == "__main__":
    main()