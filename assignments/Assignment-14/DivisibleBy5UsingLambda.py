# Write a lambda function which accepts one number and return true if divisible by 5.

divisible_by_5 = lambda x: True if x % 5 == 0 else False

def main():
    No = int(input("Enter a number: "))
    result = divisible_by_5(No)
    if result:
        print(No, "is divisible by 5.")
    else:
        print(No, "is not divisible by 5.")

if __name__ == "__main__":
    main()