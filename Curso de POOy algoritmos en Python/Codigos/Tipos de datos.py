class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def say_hello(self, other_person):
        return print(
f"""Hi! {other_person.name}, i`m {self.name}.

I`m {self.age} years.""")
         
if __name__ == "__main__":
    juan = person("Juan", 27)
    paola = person("Paola", 25)
    
    juan.say_hello(paola)