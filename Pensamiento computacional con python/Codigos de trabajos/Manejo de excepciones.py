def divide_elementos_lista(lista, divisor):
    try:
        return [i / divisor for i in lista]
    except ZeroDivisionError as zero:
        print(zero)
        return lista


def run():
    lista = list(range(11))
    divisor = 5
    resultado = divide_elementos_lista(lista, divisor)
    print(resultado)


if __name__ == "__main__":
    run()