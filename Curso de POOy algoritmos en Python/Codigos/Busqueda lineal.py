import random
import time


def lineal_search(list, objective):
    match = False
    
    for element in list: # O(n) - Lineal, porque la complejidad crece conforme crece la lista
        if element == objective:
            match = True
            break
        
    return match


if __name__ == "__main__":
    list_size = int(input("List size: "))
    objective = int(input("What number you want to find?: "))
    
    init = time.time()
    list = [random.randint(0, 100) for i in range(list_size)]
    list = sorted(list)
    found = lineal_search(list, objective)
    final = time.time()
    print(list)
    print(f'The element {objective} {"is here" if found else "don´t here"} in the list')
    print(final - init)