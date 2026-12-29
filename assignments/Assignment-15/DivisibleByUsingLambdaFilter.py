# Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

is_divisible = lambda x : x % 5 == 0 and x % 3 == 0

def main():
    list_of_numbers = []
    n = int(input("Enter the number of elements in the list: "))
    print("Enter the elements of the list:")
    for i in range(n):
        no = int(input())
        list_of_numbers.append(no)
    list_of_numbers = list(filter(is_divisible, list_of_numbers))
    print("The numbers divisible by both 3 and 5 in the list are:", list_of_numbers)

if __name__ == "__main__":
    main()