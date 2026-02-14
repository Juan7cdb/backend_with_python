from tkinter import Y


class Coordinates:
    
    
    def __init__(self, x_date, y_date):
        self.x_date = x_date
        self.y_date = y_date
        
    
    def distance(self, other_coordinate):
        x_diff = (self.x_date - other_coordinate.x_date)**2
        y_diff = (self.y_date - other_coordinate.y_date)**2
        return (x_diff + y_diff)**0.5
 
    
if __name__ == "__main__":
    coor_1 = Coordinates(3, 30)
    coor_2 = Coordinates(5, 21)
    
    print(f"The distance is {round(coor_1.distance(coor_2), 2)} m.")        