import random
import time


def bubble_sort(list):
    n = len(list)
    
    for i in range(n):
        for j in range(0, n - i - 1): # O(n**2), this not good
            if list[j] > list[j + 1]:
                #Swapping
                list[j], list[j + 1] = list[j + 1], list[j]
    return list     

if __name__ == "__main__":
    list_size = int(input("What is the list size?: "))
    
    start = time.time()
    list = [random.randint(0, 100) for i in range(list_size)]
    print(list)
    
    sorted_list = bubble_sort(list)
    finish = time.time()
    timming = finish - start
    print(sorted_list)
    print(timming)