# Write a program which accepts marks and displays grade.
# condition example:
# >= 75     : Distinction
# >=60      : First Class
# >=50      : Second Class
# <50      : Fail

def MarksGrade(marks):
    if (marks >= 75):
        return "Distinction"
    elif (marks >= 60):
        return "First Class"
    elif (marks >= 50):
        return "Second Class"
    else:
        return "Fail"

def main():
    marks = float(input("Enter the marks: "))
    grade = MarksGrade(marks)
    print("The grade is:", grade)

if __name__ == "__main__":
    main()