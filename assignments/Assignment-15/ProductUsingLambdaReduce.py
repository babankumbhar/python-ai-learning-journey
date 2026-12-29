# Write a lambda function using reduce() which accepts a list of numbers and returns the product (multiplication) of all elements.

from functools import reduce
Product = lambda x, y : x * y

def main():
    list_of_numbers = []
    n = int(input("Enter the number of elements in the list: "))
    print("Enter the elements of the list:")
    for i in range(n):
        no = int(input())
        list_of_numbers.append(no)
    result = reduce(Product, list_of_numbers)
    print("The product of the numbers in the list is:", result)

if __name__ == "__main__":
    main()