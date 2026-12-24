# Write a program which accepts one number and print muliplication table of that number.
def MultiplicationTable(Value):
    for i in range(1, 11):
        return Value * i

def main():
    No = int(input("Enter a number: "))
    Result = MultiplicationTable(No)
    print("The multiplication table of", No, "is:")
    for i in range(1, 11):
        print(No, "*", i, "=", Result)

if __name__ == "__main__":
    main()