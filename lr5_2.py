class Circle:
    def __init__(self, radius):
        self.radius = radius

    def get_radius(self):
        return self.radius
    
    def set_radius(self, new_radius):
        self.radius = new_radius

    def get_diametr(self):
        return self.radius*2

circl = Circle(int(input("Введите значение радиуса:")))
print("Исходный радиус", circl.get_radius())

circl.set_radius(int(input("Введите значение нового радиуса: ")))
print("Новый радиус",circl.get_radius())
