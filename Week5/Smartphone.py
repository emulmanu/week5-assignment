# Base class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"Device: {self.brand} {self.model}"

    def power_on(self):
        return f"{self.brand} {self.model} is powering on..."

    def power_off(self):
        return f"{self.brand} {self.model} is shutting down..."


# Derived class (Smartphone inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, camera_megapixels, battery):
        # Call parent constructor
        super().__init__(brand, model)
        self.storage = storage
        self.camera_megapixels = camera_megapixels
        self.battery = battery

    # Encapsulation: private attribute
    __secret_code = "1234"

    def take_photo(self):
        return f"{self.brand} {self.model} takes a photo with {self.camera_megapixels}MP camera."

    def charge(self, amount):
        self.battery += amount
        return f"Battery charged to {self.battery}%"

    def unlock(self, code):
        if code == self.__secret_code:
            return "Phone unlocked successfully!"
        else:
            return "Incorrect code. Access denied."

    # Polymorphism: overriding method
    def device_info(self):
        return f"Smartphone: {self.brand} {self.model} | Storage: {self.storage}GB | Camera: {self.camera_megapixels}MP"


# Example usage
phone1 = Smartphone("Samsung", "Galaxy S24", 256, 108, 80)
phone2 = Smartphone("Apple", "iPhone 15", 512, 48, 60)

print(phone1.device_info())
print(phone1.take_photo())
print(phone1.charge(15))
print(phone1.unlock("0000"))   # Wrong code
print(phone1.unlock("1234"))   # Correct code
print(phone2.device_info())
