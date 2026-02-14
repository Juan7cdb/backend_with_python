def run():
    user = input("Hola, bienvenido a este programa, cual es tu nombre?: ")
    user = user.capitalize()
    objetivo = int(input(f"Perfecto {user}, por favor escribe un numero: "))
    # El epsilon es para ver que tan preciso queremos ser
    epsilon = 0.01
    paso = epsilon ** 2
    respuesta = 0.0

    while abs(respuesta ** 2 - objetivo) >= epsilon and respuesta <= objetivo:
        # Muestra el proceso
        # print(abs(respuesta ** 2 - objetivo))
        respuesta+= paso
    
    if abs(respuesta ** 2 - objetivo) >= epsilon:
        print(f"No se encontro la raiz cuadrada de {objetivo}.")
    
    else:
        print(f"La raiz cuadrada de {objetivo} es {round(respuesta, 2)}.")


if __name__ == "__main__":
    run()