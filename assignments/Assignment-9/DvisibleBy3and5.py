# Write aprogram which accepts one number and check whether it is divisible by 3 and 5.

def DvisibleBy3and5(Value):
    if (Value % 3 == 0 and Value % 5 == 0):
        return True
    else:
        return False

def main():
    No = int(input("Enter a number: "))
    result = DvisibleBy3and5(No)
    if (result == True):
        print(No, "is divisible by both 3 and 5.")
    else:
        print(No, "is not divisible by both 3 and 5.")

if __name__ == "__main__":
    main()