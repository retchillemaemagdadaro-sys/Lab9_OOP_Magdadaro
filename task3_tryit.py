class Device:
    def __init__(self, device_name):
        self.device_name = device_name

    def power_on(self):
        return f"{self.device_name} is powering on..."

class Smartphone(Device):
    def power_on(self):
        return f"{self.device_name} smartphone is booting up the OS."

generic_device = Device("Generic Gadget")
my_phone = Smartphone("Samsung Galaxy")

print(generic_device.power_on())
print(my_phone.power_on())