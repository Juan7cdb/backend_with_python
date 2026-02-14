class Washer:
    
    
    def __init__(self):
        pass
    
    
    def Wash(self, temperture = "cold"):
        self._fill_water_tank(temperture)
        self._add_soap()
        self._wash()
        self._centrifuge()
        
        
    def _fill_water_tank(self, temperture):
        print(f"LLenando tanque de agua a {temperture}")
        
    
    def _add_soap(self):
        print(f"Añadiendo el jabón")
        
        
    def _wash(self):
        print(f"Lavando la ropa")
        
        
    def _centrifuge(self):
        print(f"Centrifugando la ropa")
        
        
if __name__ == "__main__":
    washer = Washer()
    washer.Wash()