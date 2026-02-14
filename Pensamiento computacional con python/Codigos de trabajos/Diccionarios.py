def run():
    user = input("Hola, cual es tu nombre?: ").capitalize()
    my_dict = {
        "David": 35,
        "Paola": 25,
        "Juan": 27,
        "Antonella": 3,
        "Matias": 2,
    }
    my_dict.get("Felipe", 40)
    print(my_dict)

    del my_dict["Paola"]
    print(my_dict)

    for llave in my_dict.keys():
        print(llave)

    for values in my_dict.values():
        print(values)

    for key, values in my_dict.items():
        print(key, values)

    #La sintaxis para hacer dicts comprehension es:

    new_dict = {i for i in range(101) if i % 2 == 1}
    print(new_dict)


if __name__ == "__main__":
    run()