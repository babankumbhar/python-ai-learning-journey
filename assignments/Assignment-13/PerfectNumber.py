# write a program which accept one number and check whether it is perfect number or not.

def is_perfect_number(num):
    if (num <= 0):
        return False  # Perfect numbers are positive integers

    sum_of_divisors = 0
    for i in range(1, num):
        if (num % i == 0):
            sum_of_divisors = sum_of_divisors + i

    return sum_of_divisors == num

def main():
    number = int(input("Enter a number: "))
    if is_perfect_number(number):
        print(f"{number} is a perfect number.")
    else:
        print(f"{number} is not a perfect number.")

if __name__ == "__main__":
    main()