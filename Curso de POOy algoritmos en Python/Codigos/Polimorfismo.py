class Person:
    
    
    def __init__(self, name):
        self.name = name
    
    
    def Go(self):
        print(f"I going")
        

class Biker(Person):
    
    
    def __init__(self, name):
        super().__init__(name)
        
    
    def Go(self):
        print(f"I going in my bike")
        
        
def main():
    person = Person("Juan")
    person.Go()
    
    biker = Biker("Paola")
    biker.Go()


if __name__ == "__main__":
    main()