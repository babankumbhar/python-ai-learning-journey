# Write a program which accepts one number and check whether it is prime or not.

def PrimeNumber(Value):
    if (Value <= 1):
        return False
   # for i in range(2, int(Value ** 0.5) + 1):  //Optimized version of the loop to check for factors only up to the square root of the number
    for i in range(2, Value):
        if (Value % i == 0):
            return False
    return True

def main():
    No = int(input("Enter a number: "))
    if PrimeNumber(No):
        print(No, "is a prime number.")
    else:
        print(No, "is not a prime number.")

if __name__ == "__main__":
    main()