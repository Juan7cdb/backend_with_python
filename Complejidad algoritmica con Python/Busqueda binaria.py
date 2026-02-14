# Divide y conquista!

import random
import time


def binary_search(list, start, end, objetive):
    print(f"Searching {objetive} in {list[start]} and {list[end -1]}") # Simepre que venimos de un len, cuando accedemos por indice ponemos el final - 1, como este ejemplo
    if start > end:
        return False
    
    # Dividir las listas en 2
    half = (start + end) // 2 # Doble linea significa división de enteros
    if list[half] == objetive:
        return True
    elif list[half] < objetive:
        return binary_search(list, half + 1, end, objetive)
    else:
        return binary_search(list, start, half -1, objetive)
    

if __name__ == "__main__":
    size_list = int(input("Type the list size: "))
    objetive = int(input("Type the number that you want to search: "))
    
    time_start = time.time()
    
    # Debemos ordenar primero la lista con la función sorted()
    list = sorted([random.randint(0, 101) for number in range(size_list)])
    
    """
    Debemos hacer el signature, que es lo que espera nuesta busuqeda binaria
    La busqueda binaria recibe la lista, luego 2 indices de donde inicia y donde termina la longitud de la lista y mirar el objetivo de la lista
    Usaremos indices para movernos dentro de la lista en vez de ir haciendo listas más pequeñas
    """
    found = binary_search(list, 0, len(list), objetive)
    
    print(list)
# Esto es un operador ternario, podemos generar un if/else directamente en una linea de codigo ue suele ser en un print
# Es muy inportante que cuando se hace esto las comillas del if/else deben ser diferentes a las del print 
    print(f"The element {objetive} {'is' if found else 'isn´t'} in the list")
    time_end = time.time()
    print(f"The execution time of the binary_search is {time_end - time_start}")