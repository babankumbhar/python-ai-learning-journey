# Write a lambda function which accepts two numbers and returns the minimum number.
min_no = lambda x, y: x if x < y else y if x > y else "Both numbers are equal"
# Recommended: use a normal function with if-elif-else because it is easier to read and understand.
# Lambda is better suited for simple expressions.

def main():
    No1 = int(input("Enter the first number: "))
    No2 = int(input("Enter the second number: "))
    result = min_no(No1, No2)
    print("The minimum of", No1, "and", No2, "is:", result)

if __name__ == "__main__":
    main()