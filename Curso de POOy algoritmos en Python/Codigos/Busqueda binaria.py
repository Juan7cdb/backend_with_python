import random
import time

from numpy import half


def search_binary(list, start, finish, objective):
    # Para entender lo que esta pasando haremos un print
    print(f"Searching {objective} in {list[start]} and {list[finish - 1]}")
    if start > finish:
        return False
    
    half = (start + finish) // 2
    
    if list[half] == objective:
        return True
    elif list[half] < objective:
        return search_binary(list, half + 1, finish, objective)
    else:
        return search_binary(list, start, half - 1, objective)
    


if __name__ == "__main__":
    list_size = int(input("What is the list size?: "))
    objective = int(input("What number you want to find?: "))
    
    init = time.time()
    list = sorted([random.randint(0, 100) for i in range(list_size)])
    found = search_binary(list, 0, len(list), objective)
    final = time.time()
    
    print(list)
    print(f'The element {objective} {"is here" if found else "don´t here"} in the list')
    print(final - init)