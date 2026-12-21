# What is the user defined function? Write a function to accept a two numners and return their multiplication
# User-Defined Function is a function created by the programmer to perform a specific task.
# Instead of writing the same code repeatedly, we can create a function once and call it whenever needed.
import ArithmeticClient
def main():
    Value1 = int(input("Enter the first number: "))
    Value2 = int(input("Enter the second number: "))
    result = ArithmeticClient.multiplication(Value1, Value2)
    print("The multiplication Is : ", result)

if __name__ == "__main__":
    main()    