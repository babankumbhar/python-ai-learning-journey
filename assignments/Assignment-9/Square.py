# Write a program which accepts one number and prints suare of that number.

def Square(Value):
    return Value * Value    

def main():
    No = int(input("Enter a number: "))
    result = Square(No)
    print("The square of", No, "is", result)

if __name__ == "__main__":
    main()