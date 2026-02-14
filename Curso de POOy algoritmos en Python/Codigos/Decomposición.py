class Car:
    
    
    def __init__(self, model, brand, color, class_type):
        self.model = model
        self.brand = brand
        self.color = color
        self._status = "Quiet"
        self.motor = Motor(cylinders = 4)
        
        
    def accelerate(self, type = "decelerate"):
        if type == "speed up":
            self._Motor.inyection_fuel(10)
        else:
            self._Motor.inyection_fuel(2)
    
        self._status = "Move on"
       
        
class Motor:
    def __init__(self, cylinders, type = "Fuel"):
        self.cylinders = cylinders
        self.type = type
        self.temperture = 0
        
    
    def fuel_inyection(self, amount):
        self.amout = amount