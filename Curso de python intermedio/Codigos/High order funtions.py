from functools import reduce


def run():
    # Filter funtion
    
    my_list = [1, 4, 5, 6, 8, 9, 13, 15, 22, 24, 26, 27, 29]
    odd = [i for i in my_list if i % 2 != 0]
    print(odd)

    my_list = [1, 4, 5, 6, 8, 9, 13, 15, 22, 24, 26, 27, 29]
    odd = list(filter(lambda x: x % 2 != 0, my_list))
    print(odd)


    # Map funtion

    my_list = [1, 4, 5, 6, 8, 9, 13, 15, 22, 24, 26, 27, 29]
    square = [i ** 2 for i in my_list]
    print(square)

    my_list = [1, 4, 5, 6, 8, 9, 13, 15, 22, 24, 26, 27, 29]
    square = list(map(lambda x: x **2 , my_list))
    print(square)


    # Reduce funtion

    my_lis = [2, 2, 2, 2, 2]
    all_multiplicade = 1
    for i in my_lis:
        all_multiplicade = all_multiplicade * i
    print(all_multiplicade)

    my_listy = [2, 2, 2, 2, 2]
    all_multiplicade = reduce(lambda a, b: a * b, my_listy)
    print(all_multiplicade)


if __name__ == "__main__":
    run()