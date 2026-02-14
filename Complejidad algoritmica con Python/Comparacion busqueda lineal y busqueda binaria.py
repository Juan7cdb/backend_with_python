# Comparation in the lineal search algoritms and binary search algoritm 
import random
import time


def binary_search(list, start, end, objetive, binary_iterations=0):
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
    
    
def lineal_search(list, objetive):
    match = False
    for element in list: 
        if element == objetive:
            match = True
            break
    return match


if __name__ == "__main__":
    size_list = int(input("Type the list size: "))
    objetive = int(input("Type the number that you want to search: "))
    
    # Binary search algoritm
    time_start_binary_search = time.time()
    list_binary_search = sorted([random.randint(0, 1000) for number in range(size_list)])
    found_binary_search = binary_search(list_binary_search, 0, len(list_binary_search), objetive)
    print(list_binary_search)
    print(f"The element {objetive} {'is' if found_binary_search else 'isn´t'} in the list")
    time_end_binary_search = time.time()
    print(f"The execution time of the binary_search is {time_end_binary_search - time_start_binary_search}")
    
    
    # Lineal search algortim
    time_start__lineal_search = time.time()
    list_lineal_search = [random.randint(0, 1000) for i in range(size_list)]
    found_lineal_search = lineal_search(list_lineal_search, objetive)
    print(list_lineal_search)
    print(f'The objetive {objetive} {"is" if found_lineal_search else "isn´t"} in the list') 
    time_end_lineal_search = time.time()
    print(f"The execution time of the lineal_search is {time_end_lineal_search - time_start__lineal_search}")