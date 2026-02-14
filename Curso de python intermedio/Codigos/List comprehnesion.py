def run():
    # Intento que pide hacer facundo a nuestra manera 
    # antes de empezar la clase
     
    my_list = []
    for i in range(1, 101):
        result = i ** 2
        my_list.append(result)

    print(my_list)


    my_list = []
    for i in range(1, 101):
        if i % 3 != 0:
            result = i ** 2
            my_list.append(result)

    print(my_list)

    # List Comprehension
    # [Elemen for element in iterable if condition]

    numero_al_cuadrado = [i ** 2 for i in range(1, 101) if i % 3 != 0]
    print(numero_al_cuadrado)



if __name__ == "__main__":
    run()