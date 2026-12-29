# Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5

is_long = lambda s : len(s) > 5

def main():
    list_of_strings = []
    n = int(input("Enter the number of elements in the list: "))
    print("Enter the elements of the list:")
    for i in range(n):
        s = input()
        list_of_strings.append(s)
    list_of_strings = list(filter(is_long, list_of_strings))
    print("The strings with length greater than 5 are:", list_of_strings)

if __name__ == "__main__":
    main()