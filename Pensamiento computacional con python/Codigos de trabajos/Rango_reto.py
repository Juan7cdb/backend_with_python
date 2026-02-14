def run():
    user = input("Hola,cual es tu nombre?: ").capitalize()
    print(f"{user} estos son los numeros impares:")
    for i in range(1, 100, 2):
        print(i)


if __name__ == "__main__":
    run()