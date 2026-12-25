# Write a program which accepts redius of a circle and prints area.

def CircleArea(radius):
    if (radius <= 0):
        return False  # Area is not defined for non-positive radius
    area = 3.14159 * radius * radius
    return area

def main():
    radius = float(input("Enter the radius of the circle: "))
    area = CircleArea(radius)
    if (area == False):
        print("Please enter a positive value for the radius.")
    else:
        print("The area of the circle is:", area)

if __name__ == "__main__":
    main()