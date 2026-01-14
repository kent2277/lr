class Vehicle:
    def __init__(self,make, model):
        self.make = make
        self.model = model

    def get_info(self):
        return f"Марка: {self.make}, Модель: {self.model}"
    
class Car(Vehicle):
    def __init__(self, make, model,fuel_type):
        super().__init__(make, model)
        self.fuel_type = fuel_type
    
    def get_info(self):
        return f"Марка: {self.make}, Модель: {self.model}, Тип топлива: {self.fuel_type}"

vehicle = Vehicle("Tesla","Model 3")
print("Автомобиль:",vehicle.get_info())
car = Car("Tesla","Model 3","электричество")
print("Автомобиль:",car.get_info())
