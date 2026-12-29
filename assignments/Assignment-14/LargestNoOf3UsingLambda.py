# Write a lambda function which accepts three numbers and returns the largest number.
max_no = lambda x, y, z: x if x > y and x > z else y if y > z else z
# Recommended: use a normal function with if-elif-else because it is easier to read and understand.
# Lambda is better suited for simple expressions.
def main():
    No1 = int(input("Enter the first number: "))
    No2 = int(input("Enter the second number: "))
    No3 = int(input("Enter the third number: "))
    result = max_no(No1, No2, No3)
    print("The largest of", No1, "and", No2, "and", No3, "is:", result)

if __name__ == "__main__":
    main()