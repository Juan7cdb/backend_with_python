def run():
    my_list = [1, "juan", False, 3.14]
    my_dict = {"Firstname": "Juan", "Lastname": "Camargo"}

    super_list =[
        {"Firstname": "Juan", "Lastname": "Camargo"},
        {"Firstname": "David", "Lastname": "Mora"},
        {"Firstname": "Paola", "Lastname": "Velasquez"},
        {"Firstname": "Matias", "Lastname": "Mora"},
        {"Firstname": "Antonella", "Lastname": "Velasquez"},
    ]

    super_dicts ={
        "Natural_nums": [1, 2, 3, 4, 5, 6, 7, 8, 9, 0],
        "Integer_nums": [-3, -2, -1, 0, 1, 2, 3],
        "floating_nums": [3.14, 2,54, 2.54, 23.5, 6.5],
    }

    for key, value in super_dicts.items():
        print(key, " ", value)

    for i in super_list:
        for key, value in i.items():
            print(key, " ", value)


if __name__ == "__main__":
    run()