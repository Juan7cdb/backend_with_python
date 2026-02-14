def run():
    #range(comienzo, termina, pasos)
    my_range = range(0, 11, 2)
    other_range = range(0, 21, 3)
    for i in other_range:
        print(i)
    
    print(id(my_range))

    print(my_range is other_range)

    for i in range(0, 101, 2):
        print(i)


if __name__ == "__main__":
    run()