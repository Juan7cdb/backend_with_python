import random
import time


def merge_sort(list):
    # Primera parte del codigo tiene crecimiento logaritmico O(log n)
    if len(list) > 1:
        half = len(list) // 2
        left = list[:half]
        rigth = list[half:]
        
        # Llamada recursiva a la mitad
        merge_sort(left)
        merge_sort(rigth)
        
        # Iteradores para recorrer las sublistas
        i = 0
        j = 0
        
        # Iterador lista principal
        k = 0
        
        # Segunda parte del algoritmo
        
        while i < len(left) and j < len(rigth):
            if left[i] < rigth[j]:
                list[k] = left[i]
                i += 1
            else:
                list[k] = rigth[j]
                j += 1
            k += 1
            
        while i < len(left):
            list[k] = left[i]
            i += 1
            k += 1
            
        while j < len(rigth):
            list[k] = rigth[j]
            j += 1
            k += 1
    return list
            

if __name__ == "__main__":
    list_size = int(input("What is the list size?: "))
    
    start = time.time()
    list = [random.randint(0,100) for i in range (list_size)]
    print(list)
    print("-" * 20)
    
    sort_list = merge_sort(list)
    finish = time.time()
    timming = finish - start
    print(sort_list)
    print(f"This is the time it takes for the algorithm to execute: {timming} ")