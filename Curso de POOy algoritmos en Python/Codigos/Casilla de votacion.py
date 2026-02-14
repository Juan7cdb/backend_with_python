class Polling_place:
    
    
    def __init__(self, id, country):
        self.__id = id
        self.__country = country
        self.__state = None
        
        
    @property
    def state(self):
        return self.__state 
    
    
    @state.setter
    def state(self, state):
        if state in self.__state:
            self.__state = state
        else:
            raise ValueError(f"The state {state} aren´t in the list")
        
        
polling= Polling_place(123, ["Bogotá", "Villavicencio"])
polling.state = "Bogotá"
print(polling.state)
