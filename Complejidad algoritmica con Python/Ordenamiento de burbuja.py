# Compara los elementos adyacentes y ordena la lista, vamos a reocrrer la lista n veces

import random
import time


def ordenamiendo_burbuja(lista):
    longitud_lista = len(lista)
    for element in range(longitud_lista):
        for element_2 in range(0 , longitud_lista - element - 1):
            if lista[element_2] > lista[element_2 + 1]:
                lista[element_2], lista[element_2 + 1] = lista[element_2 + 1],lista[element_2] # Intercambio de variables y reasignación
    return lista


if __name__ == "__main__":
    tamaño_de_lista = int(input("Que tamaño será la lista: "))
    
    tiempo_inicio = time.time()
    lista = [random.randint(0, 101) for numero in range(tamaño_de_lista)]
    print(f"Los numero escogidos son: {lista}")
    
    lista_ordenada = ordenamiendo_burbuja(lista)
    print(f"La lista ordenada es: {lista_ordenada}")
    tiempo_final = time.time()
    
    print(f"El algoritmo tardo {tiempo_final - tiempo_inicio} en realizarse")