# Question: 9) Write a program to take user's name and age and display:
# Hello <Name>, you will turn <age+1> next year
name =  input("What is your name: ")
age = int(input("Enter your age: "))
next_year_age = age + 1
print("Hello " + name + ", you will turn " + str(next_year_age) + " next year")