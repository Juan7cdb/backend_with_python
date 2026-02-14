# Se dividen las listas en sublistas hasta quedar de 1 o 0 elementos
# Este es un algoritmo 

import random
import time


def ordenamiento_por_mezcla(lista):
#Primeroa sección del algoritmo
    if len(lista) > 1:
        mitad = len(lista) // 2 # Saca la mitad de la lista
        lista_izquierda = lista[:mitad] #Pone los numero que esten menores de la mitad
        lista_derecha = lista[mitad:] #Pone los numero que esten mayores a la mitad
        print(lista_izquierda, "*" * 5, lista_derecha) #Print statement para ver como se hacen más pequeñas las listas
        
        #Llamada recursiva en cada mitad
        ordenamiento_por_mezcla(lista_izquierda)
        ordenamiento_por_mezcla(lista_derecha)
        
#Segunda sesion del algoritmo

        #Iteradores para recorrer las sublistas
        iterador1 = 0
        iterador2 = 0
        
        #Iterador para la lista principal
        iterador_principal = 0
        
        while iterador1 < len(lista_izquierda) and iterador2 < len(lista_derecha):
            if lista_izquierda[iterador1] < lista_derecha[iterador2]:
                lista[iterador_principal] = lista_izquierda[iterador1]
                iterador1 += 1
            else:
                lista[iterador_principal] = lista_derecha[iterador2]
                iterador2 += 1
            iterador_principal += 1
            
        while iterador1 < len(lista_izquierda):
            lista[iterador_principal] = lista_izquierda[iterador1]
            iterador1 += 1
            iterador_principal +=1
            
        while iterador2 < len(lista_derecha):
            lista[iterador_principal] = lista_derecha[iterador2]
            iterador2 += 1
            iterador_principal +=1
        print(f"Izquierda: {lista_izquierda} | Derecha: {lista_derecha}") #Print statement: mostrara cada una de las listas
        print(lista) #Print statement: Como se reconstruye la lista
        print("-" * 10)
    return lista           


if __name__ == "__main__":
    tamaño_lista = int(input("Ingresa el tamaño de la lista: "))
    
    tiempo_inicio = time.time()
    lista = [random.randint(0, 101) for numero in range(tamaño_lista)]
    print(f"Los valores alatorio que se tomaron como prueba son: {lista}")
    print("-" * 20)
    lista_ordenada = ordenamiento_por_mezcla(lista)
    print(f"La lista ordenada es: {lista_ordenada}")
    print("-" * 20)
    tiempo_final = time.time()
    print(f"El algortmo tardo {tiempo_final - tiempo_inicio}")