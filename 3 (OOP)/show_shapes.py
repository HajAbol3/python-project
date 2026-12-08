PI = 3.14159


class Shape:
    """کلاس والد: هر شکل یک اسم دارد و باید مساحت، محیط و نمایش را تعریف کند"""

    def __init__(self, name):
        self.name = name

    def area(self):
        return 0

    def perimeter(self):
        return 0

    def draw(self):
        pass

    def info(self):
        print(f"\n=== {self.name} ===")
        self.draw()
        print(f"مساحت: {self.area():.2f}")
        print(f"محیط:  {self.perimeter():.2f}")


class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("مستطیل")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def draw(self):
        for row in range(self.height):
            if row == 0 or row == self.height - 1:
                print("* " * self.width)
            else:
                print("* " + "  " * (self.width - 2) + "*")


class Square(Rectangle):
    """مربع حالت خاصی از مستطیل است: عرض و ارتفاعش برابر است"""

    def __init__(self, side):
        super().__init__(side, side)
        self.name = "مربع"


class Triangle(Shape):
    """مثلث متساوی‌الساقین که با ارتفاع مشخص می‌شود"""

    def __init__(self, height):
        super().__init__("مثلث")
        self.height = height

    def area(self):
        return self.base() * self.height / 2

    def base(self):
        return 2 * self.height - 1

    def side(self):
        return (self.height ** 2 + (self.base() / 2) ** 2) ** 0.5

    def perimeter(self):
        return self.base() + 2 * self.side()

    def draw(self):
        for row in range(1, self.height + 1):
            spaces = " " * (self.height - row)
            stars = "*" * (2 * row - 1)
            print(spaces + stars)


class Circle(Shape):
    def __init__(self, radius):
        super().__init__("دایره")
        self.radius = radius

    def area(self):
        return PI * self.radius ** 2

    def perimeter(self):
        return 2 * PI * self.radius

    def draw(self):
        r = self.radius
        for y in range(-r, r + 1):
            line = ""
            for x in range(-r, r + 1):
                if abs((x * x + y * y) ** 0.5 - r) < 0.5:
                    line += "* "
                else:
                    line += "  "
            print(line)



shapes = [
    Rectangle(10, 4),
    Square(5),
    Triangle(5),
    Circle(6),
]

for s in shapes:
    s.info()