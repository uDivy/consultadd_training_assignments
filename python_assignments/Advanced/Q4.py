class Shape:
    def area(self):
        print(0)

class Square(Shape):
    def __init__(self, length):
        self.length = length

    def area(self):
        print(self.length ** 2)

if __name__ == "__main__":
    try:
        user_length = float(input("Enter the length of the square: "))
        shape = Shape()
        square = Square(user_length)
        
        print("Shape area:")
        shape.area()
        print("Square area:")
        square.area()
    except ValueError:
        print("Invalid input. Please enter a number.")
