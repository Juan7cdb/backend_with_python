# 2 Tipos de recursividad

# Algoritmica: Forma de crear soluciones utilizando el
# principio de divide y venceras
# partes pequeños que resuelvan un gran problema

# Programatica: Tecnica mediante la cual una
# función se llama a si misma

#El limite de recursividad en pythn es 1000

def factorial(n):
    """[calcula el factorial de n]

    Args:
        n ([int > 0]): [return n]
    """
    print(n)
    if n == 1:
        return 1
    
    return n * factorial(n - 1)


def run():
    user = input("Hola, cual es tu nombre?: ")
    user = user.capitalize()
    n = int(input(f"{user}, por favor escribe un numero entero: "))
    resultado = factorial(n)
    print(f"El resultado factorial de {n} es {resultado}.")


if __name__ == "__main__":
    run()
