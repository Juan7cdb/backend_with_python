class punto:
    # Nótese que no ninguna clase de herencia
    def __init__(self, x):
        # Creo cualquier método, en este caso el constructor
        self.x = x

    def __init__(self, x, y):
        # Mi primer caso de sobrecarga
        self.x = x
        self.y = y

    def __init__(self, x, y, z):
        # Mi segundo caso de sobrecarga
        self.x = x
        self.y = y
        self.z = z
        

# Como pueden ver puede ser productivo en algunos casos,
# pero empieza a ser contraproducente cuando se usa demasiado