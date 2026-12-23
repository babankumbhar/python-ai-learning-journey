CheckEven = lambda No: (No % 2 == 0)

Increment = lambda No : No+1

def main():
    Data = [1,2,3,4,5,6]

    print("Input data : ", Data)

    FData = list(filter(CheckEven, Data))

    print("Data after filter : ",FData)

    MData = list(map(Increment, FData))

    print("Data after map : ",MData)

if __name__ == "__main__":
    main()