# Write a lambda function which accepts one number and returns the cube of that number.

cube = lambda x: x ** 3

def main():
    No = int(input("Enter a number: "))
    result = cube(No)
    print("The cube of", No, "is:", result)   

if __name__ == "__main__":
    main()