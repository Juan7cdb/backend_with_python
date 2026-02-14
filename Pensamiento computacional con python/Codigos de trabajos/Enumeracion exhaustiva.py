def run():
    user = input("Hola, cual es tu nombre?: ")
    user = user.capitalize()
    objetivo = float(input(f"""
    En este programa trataremos de darte la raiz cuadrada de tu numero.

    {user}, por favor escribe un numero: """))
    respuesta = 0

    while respuesta ** 2 < objetivo:
        respuesta += 1

    if respuesta ** 2 == objetivo:
        print(f"{user},la raiz cuadrada de {objetivo} es {respuesta}.")

    else:
        print(f"{user}, {objetivo} no tiene raiz cuadrada exacta.")


if __name__ == "__main__":
    run()