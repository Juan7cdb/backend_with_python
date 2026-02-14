def run():
    user = input("Hola, cual es tu nombre?: ")
    user = user.capitalize()
    numb_1 = int(input(f"{user}, por favor ingresa un numero: "))
    numb_2 = int(input(f"Perfecto {user}, ahora ingresa otro numero: "))

    if numb_1 > numb_2:
        print(f"{user}, el {numb_1} es más grande que el {numb_2}.")
    elif numb_1 < numb_2:
        print(f"{user}, el {numb_1} es más pequeño que el {numb_2}.")
    else:
        print(f"{user}, ambos numeros son iguales.")


if __name__ == "__main__":
    run()