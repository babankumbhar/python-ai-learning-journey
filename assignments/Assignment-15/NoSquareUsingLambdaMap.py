# Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.

squares = lambda x : x**2

def main():
    list_of_numbers = []
    n = int(input("Enter the number of elements in the list: "))
    print("Enter the elements of the list:")
    for i in range(n):
        no = int(input())
        list_of_numbers.append(no)
    list_of_numbers = list(map(squares, list_of_numbers))
    print("The squares of the numbers in the list are:", list_of_numbers)

if __name__ == "__main__":
    main()