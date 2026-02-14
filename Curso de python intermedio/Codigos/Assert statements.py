def divisor(num):
    divisor = [i for i in range(1, num + 1) if num % i == 0]
    return divisor


def run():
    user = input("Hola, cual es tu nombre?: ").capitalize()
    num = input(f"{user}, por favor escribe el numero al que determinaras sus divisores: ")
    assert num.isnumeric() and num > 0, "Debes ingresar un numero positivo."
    div = divisor(int(num))
    print(f"""
    {user}, los divisores de {num} son:

    {str(div)}
    """)


if __name__ == "__main__":
    run()