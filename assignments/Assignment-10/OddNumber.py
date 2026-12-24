# Write a program which accepts onen number and prints all odd numbers till that number.

def Odd(Value):
    if (Value < 0):
        return False
    odd_numbers = []
    for i in range(1, Value + 1):
        if i % 2 != 0:
            odd_numbers.append(i)
    return odd_numbers

def main():
    No = int(input("Enter a number: "))
    result = Odd(No)
    if (result == False):
        print("Please enter a positive number.")
    else:
        print("The odd numbers up to", No, "are:", result)

if __name__ == "__main__":
    main()