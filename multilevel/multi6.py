class device:
    def power_on(self):
        print("power is on")
class laptop(device):
    def coding(self):
        print("coding on laptop")
class mobile(device):
    def call(self):
        print("calling from mobile")
s=laptop()
e=mobile()
s.power_on()
s.coding()
e.power_on()
e.call()