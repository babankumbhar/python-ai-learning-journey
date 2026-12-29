# Write a lambda function which accepts two numbers and returns Additions.

add = lambda a, b: a + b

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    result = add(No1, No2)
    print("Addition of", No1, "and", No2, "is:", result)

if __name__ == "__main__":
    main()