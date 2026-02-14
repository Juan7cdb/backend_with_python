def run():
    user = input("Hola, cual es tu nombre?: ").capitalize()
    a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(a)
    print(id(a))

    c = list(a)
    print(c)
    print(id(c))

    d = a[::]
    print(d)
    print(id(d))

    #SIEMPRE es mejor CLONAR una lista que mutarla

    #List comberhension

    my_list = list(range(101))
    print(my_list)

    doble = [i *2 for i in my_list]
    print(doble)

    pares = [i for i in my_list if i % 2 == 0]
    print(pares)


if __name__ == "__main__":
    run()