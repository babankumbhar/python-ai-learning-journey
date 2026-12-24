# Write a program which contains one function ChkGreater() that accept two numbers and print the greter number.

def ChkGreater(Value1, Value2):
    if (Value1 > Value2):
       return Value1
    elif (Value2 > Value1):
        return Value2
    else:
        return None


def main():
    No1 = int(input("Enter the first number: "))
    No2 = int(input("Enter the second number: "))
    result = ChkGreater(No1, No2)
    if (result == None):
        print("Both numbers are equal.")
    else:
        print("The greater number is:", result)

if __name__ == "__main__":
    main()