import random
import time

    
def ordenamiento_insercion(lista):
    for indice in range(0, len(lista)):
        valor_actual = lista[indice]
        while indice > 0 and lista[indice - 1] > valor_actual:
            lista[indice] = lista[indice - 1]
            indice -= 1
        lista[indice] = valor_actual
    return lista


if __name__ == "__main__":
    longuitud_lista = int(input("Tamaño de la lista: "))
    
    tiempo_inicio = time.time()
    lista = [random.randint(0, 101) for numero in range(longuitud_lista)]
    print(f"Los valores aleatorios de la lista son: {lista}")
    lista_ordenada = ordenamiento_insercion(lista)
    print(f"La lista ordenada es la siguiente: {lista_ordenada}")
    tiempo_final = time.time()
    print(f"El algoritmo de ordenamiento tomo un tiempo de: {tiempo_final - tiempo_inicio}")
    