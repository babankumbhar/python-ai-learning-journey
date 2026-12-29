# Write a lambda function which accepts one number and returns the square of that number.

square = lambda x: x ** 2

def main():
    No = int(input("Enter a number: "))
    result = square(No)
    print("The square of", No, "is:", result)   

if __name__ == "__main__":
    main()