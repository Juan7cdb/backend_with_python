# Este algortimo tiene una complejidad algoritmica tipo Boig O(n)


import random


def lineal_search(list, objetive):
    match = False
    for element in list: # es un O(n) porque lo mas importante es el for loop que crece según la lista pero si la lista fuera unica siempre seria un O(1)
        if element == objetive:
            match = True
            break
    return match

if __name__ == "__main__":
    list_size = int(input("Type the list size?: "))
    objetive = int(input("Type number that you find: "))
    list = [random.randint(0, 101) for i in range(list_size)]
    found = lineal_search(list, objetive)
    print(list)
    
    # Esto es un operador ternario, podemos generar un if/else directamente en una linea de codigo ue suele ser en un print
    # Es muy inportante que cuando se hace esto las comillas del if/else deben ser diferentes a las del print 
    print(f'The objetive {objetive} {"is" if found else "isn´t"} in the list') 