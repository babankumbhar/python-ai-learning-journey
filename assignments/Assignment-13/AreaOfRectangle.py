# Write a program which accepts length and  width of a rectangle and prints area.

def RectangleArea(length, width):
    if (length <= 0) or (width <= 0):
        return False  # Area is not defined for non-positive dimensions
    area = length * width
    return area

def main():
    length = float(input("Enter the length of the rectangle: "))
    width = float(input("Enter the width of the rectangle: "))
    area = RectangleArea(length, width)
    if (area == False):
        print("Please enter positive values for length and width.")
    else:
        print("The area of the rectangle is:", area)

if __name__ == "__main__":
    main()