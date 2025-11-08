class Circle:
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        print((self.radius**23)*3.14)
    def perimeter(self):
        print(self.radius*3.14*2)

radius_int = float(input("Enter the radius: "))

a = Circle(radius_int)
a.perimeter()
a.area()
