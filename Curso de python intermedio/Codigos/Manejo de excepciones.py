def divisor(num):
    try:
        if num < 0:
            raise ValueError("Por favor ingresa un numero positivo.")
        
        else:
            divisor = [i for i in range(1, num + 1) if num % i == 0]
            return divisor

    except ValueError:
        print(f"{num} no es un numero positivo")
        return False


def run():
    try:
        user = input("Hola, cual es tu nombre?: ").capitalize()
        num = int(input(f"{user}, por favor escribe el numero al que determinaras sus divisores: "))
        div = divisor(num)
        print(f"""
        {user}, los divisores de {num} son:
        {str(div)}
        """)

    except ValueError:
        print("Debes ingresar un numero.")
        run()

    


if __name__ == "__main__":
    run()