class Vehicle:
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand

    def action(self):
        print("drive")


car1 = Vehicle("red", "Honda")

print(car1.color)
print(car1.brand)
car1.action()

class Bike(Vehicle):
    def action(self):
        print("ride")


class Car(Vehicle):
    def action(self):
        print("drive")


bike1 = Bike("Black", "Honda")
car2 = Car("Red", "Toyota")

bike1.action()
car2.action()
