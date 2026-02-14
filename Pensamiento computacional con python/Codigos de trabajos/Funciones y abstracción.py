def suma(num_1, num_2):
    suma = str(round((num_1 + num_2), 1))
    return suma


def run():
    user = input("Hola,cual es tu nombre?: ")
    user = user.capitalize()
    num_1 = float(input(f"{user}, por favor escribe un numero: "))
    num_2 = float(input(f"{user}, por favor escribe otro numero: "))
    answer = suma(num_1, num_2)
    print(f"{user}, la respuesta de la suma de {num_1} y {num_2} es {answer}.")


if __name__ == "__main__":
    run()