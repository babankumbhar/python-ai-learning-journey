# Write a lambda function which accepts one number and return true if it is even number otherwise return false.

even_no = lambda x: True if x % 2 == 0 else False

def main():
    No = int(input("Enter a number: "))
    result = even_no(No)
    if result:
        print(No, "is an even number.")
    else:
        print(No, "is not an even number.")

if __name__ == "__main__":
    main()