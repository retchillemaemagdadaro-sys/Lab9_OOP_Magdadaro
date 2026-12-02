class Device:
    def power_on(self):
        return "Device is starting..."

class Smartphone(Device):
    def power_on(self):
        return "Smartphone screen lights up: Welcome!"

class Laptop(Device):
    def power_on(self):
        return "Laptop fans spin up: Booting Windows..."

def start_device(device):
    print(device.power_on())

phone = Smartphone()
laptop = Laptop()

start_device(phone)
start_device(laptop)