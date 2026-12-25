# Write a program which accepts one number and checks whether is is Palindrome or not.

def PalindromNum(Value):
    original_value = Value
    reversed_number = 0
    while (Value > 0):
        reversed_number = reversed_number * 10 + Value % 10  # Append last digit to reversed number
        Value = Value // 10  # Remove the last digit
    return original_value == reversed_number

def main():
    No = int(input("Enter a number: "))
    if PalindromNum(No):
        print(No, "is a palindrome.")
    else:
        print(No, "is not a palindrome.")

if __name__ == "__main__":
    main()
