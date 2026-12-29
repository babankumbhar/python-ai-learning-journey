# Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers

is_even = lambda x : x % 2 == 0

def main():
    list_of_numbers = []
    n = int(input("Enter the number of elements in the list: "))
    print("Enter the elements of the list:")
    for i in range(n):
        no = int(input())
        list_of_numbers.append(no)
    list_of_numbers = list(filter(is_even, list_of_numbers))
    print("The even numbers in the list are:", list_of_numbers)

if __name__ == "__main__":
    main()