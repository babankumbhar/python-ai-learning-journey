# Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.
from functools import reduce

Max = lambda x, y : x if x > y else y

def main():
    list_of_numbers = []
    n = int(input("Enter the number of elements in the list: "))
    print("Enter the elements of the list:")
    for i in range(n):
        no = int(input())
        list_of_numbers.append(no)
    result = reduce(Max, list_of_numbers)
    print("The Maximum number in the list is:", result)

if __name__ == "__main__":
    main()