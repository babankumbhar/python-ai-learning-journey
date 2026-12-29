# Write a lambda function which accepts one number and return true if it is odd number otherwise return false.

odd_no = lambda x: True if x % 2 != 0 else False

def main():
    No = int(input("Enter a number: "))
    result = odd_no(No)
    if result:
        print(No, "is an odd number.")
    else:
        print(No, "is not an odd number.")

if __name__ == "__main__":
    main()