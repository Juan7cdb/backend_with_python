# Este codigo permite saber la complejidad de un algoritmo y como alcular su tiempo de funcionamiento

import time
import sys


def factorial_1(numero):
    respuesta = 1
    
    while numero > 1:
        respuesta *= numero
        numero -= 1
    return respuesta


def factorial_2(numero):
    if numero == 1:
        return 1
    else:
        return numero * factorial_2(numero - 1)
    
    
if __name__ == "__main__":
    numero = 100
    
    start_1 = time.time()
    factorial_1(numero)
    end_1 = time.time()
    print(f"El tiempo que tomo el factorial_1 es de {end_1 - start_1}")
    
    start_2 = time.time()
    factorial_2(numero)
    end_2 = time.time()
    print(f"El tiempo que tomo el factorial_1 es de {end_2 - start_2}")