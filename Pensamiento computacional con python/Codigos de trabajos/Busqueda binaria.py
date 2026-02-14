def run():
    user = input("Hola, bienvenido a este programa, cual es tu nombre?: ")
    user = user.capitalize()
    objetivo = int(input(f"{user}, por favor escoge un numero: "))
    epsilon = 0.001
    bajo = 0.0
    alto = max(1.0, objetivo)
    respuesta = (alto + bajo) / 2

    while abs(respuesta ** 2 - objetivo) >= epsilon:
        print(f"El bajo es = {bajo}, el alto es = {alto} y la respuesta es {respuesta}.")
        if respuesta ** 2 < objetivo:
            bajo = respuesta

        else:
            alto = respuesta

        respuesta = (alto + bajo) / 2
    
    print(f"La raíz cuadrada de {objetivo} es {respuesta}.")


if __name__ == "__main__":
    run()