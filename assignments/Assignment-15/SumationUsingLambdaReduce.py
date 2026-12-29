# Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements in the list.
from functools import reduce
Sumation = lambda x, y : x + y

def main():
    list_of_numbers = []
    n = int(input("Enter the number of elements in the list: "))
    print("Enter the elements of the list:")
    for i in range(n):
        no = int(input())
        list_of_numbers.append(no)
    result = reduce(Sumation, list_of_numbers)
    print("The sum of the numbers in the list is:", result)

if __name__ == "__main__":
    main()