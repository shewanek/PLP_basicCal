# Parent class
class Smartphone:
    def __init__(self, brand, model, storage, price):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.price = price      # in USD

    def show_specs(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB, Price: ${self.price}")

    def make_call(self, number):
        print(f"Calling {number} from {self.model}... 📞")

# Inheritance: GamingPhone inherits from Smartphone
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, price, cooling_system):
        super().__init__(brand, model, storage, price)
        self.cooling_system = cooling_system

    def show_specs(self):
        super().show_specs()
        print(f"Cooling System: {self.cooling_system}")

    # Encapsulation example: private attribute
    def __activate_gaming_mode(self):
        print("Gaming Mode Activated! 🎮")

    def gaming_mode(self):
        self.__activate_gaming_mode()

# Test objects
phone1 = Smartphone("Apple", "iPhone 13 Pro Max", 256, 999)
phone2 = GamingPhone("Asus", "ROG Phone 6", 512, 1299, "Advanced Cooling")

phone1.show_specs()
phone1.make_call("123-456-7890")

print()
phone2.show_specs()
phone2.gaming_mode()
