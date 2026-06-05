class Vehicle:
    def __init__(self, speed, name):
        self.speed = speed
        self.name = name


    def  move(self):
        print(f"{self.name} is moving at 100km/h")

class Car(Vehicle):
        def honk(self):
            print("Beep beep!")

class Boat(Vehicle):
    def sail(self):
        print("Sailing the ocean")

Car = Car(100,"Toyota")
Car.move()
Car.honk()

Boat = Boat(19,"Leon")
Boat.sail()
Boat.move()

