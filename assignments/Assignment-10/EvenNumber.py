# Write a program which accepts one number and prints all even numbers till that number.

def Even(Value):
    if (Value < 0):
        return False
    even_numbers = []
    # for i in range(2, Value + 1, 2):
    #     even_numbers.append(i)

    for i in range(1, Value + 1):
        if i % 2 == 0:
            even_numbers.append(i)
    return even_numbers

def main():
    No = int(input("Enter a number: "))
    result = Even(No)
    if (result == False):
        print("Please enter a positive number.")
    else:
        print("The even numbers up to", No, "are:", result)

if __name__ == "__main__":
    main()