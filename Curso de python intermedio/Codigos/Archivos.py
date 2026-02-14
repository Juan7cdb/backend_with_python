def read():
    numbers = []
    with open("./archivo_numeros.txt", "r", encoding="utf-8") as file_numbers:
        for line in file_numbers:
            numbers.append(int(line))
        print(numbers)


def write():
    names = ["Pablo", "Juan", "Federico", "Freddy"]
    with open("./ar_nums.txt", "w", encoding="utf-8") as file_names:
        for name in names:
            file_names.write(name)
            file_names.write("\n")


def write_agregado():
    names = ["Miguel", "Facundo", "Christian", "Paola"]
    with open("./ar_nums.txt", "a", encoding="utf-8") as file_names:
        for name in names:
            file_names.write(name)
            file_names.write("\n")


def run():
    write_agregado()


if __name__ == "__main__":
    run()