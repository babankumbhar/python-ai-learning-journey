# write a program to display the type, memory address and size in bytes of a variable entered by user.
var = int(input("Enter a value: "))
print("Type:", type(var))
print("Memory Address:", id(var))
print("Size in Bytes:", len(str(var).encode('utf-8')))