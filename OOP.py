# Base class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery = battery  # in mAh

    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number} 📞")

    def charge(self, amount):
        self.battery += amount
        print(f"{self.model} charged to {self.battery} mAh 🔋")

# Inherited class
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system

    def play_game(self, game_name):
        print(f"Playing {game_name} on {self.model} 🎮 with {self.cooling_system} cooling")

# Creating objects
phone1 = Smartphone("IPhone", "16 Pro Max", 256, 8000)
phone2 = GamingPhone("Asus", "ROG Phone 7", 256, 6000, "Advanced Liquid Cooling")

# Using methods
phone1.make_call("0813404136")
phone1.charge(500)

phone2.make_call("0853404136")
phone2.play_game("Genshin Impact")
phone2.charge(1000)

class Vehicle:
    def move(self):
        pass  # Generic vehicle movement (to be overridden)

class Car(Vehicle):
    def move(self):
        print("Driving on the road 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying in the sky ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing on water ⛵")

# Testing polymorphism
vehicles = [Car(), Plane(), Boat()]

for vehicle in vehicles:
    vehicle.move()

