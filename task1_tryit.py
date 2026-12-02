class Laptop:
    def __init__(self, brand, processor, ram):
        self.brand = brand
        self.processor = processor
        self.ram = ram

    def get_specs(self):
        return f"Brand: {self.brand} | Processor: {self.processor} | RAM: {self.ram}"

my_laptop = Laptop("ASUS", "Intel Core i7", "16GB")
print(my_laptop.get_specs())