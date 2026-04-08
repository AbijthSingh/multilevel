class vehicle :
    def vehicle(self):
        print("brand:","bmw")
class car(vehicle):
    def car(self):
        print("model:","x1")
class sportsCar(car):
    def sportsCar(self):
        print("speed:","206 km/h")
c=sportsCar()
c.vehicle()
c.car()
c.sportsCar()