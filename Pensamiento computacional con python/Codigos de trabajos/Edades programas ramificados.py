def run():
    user = input("Hola, cual es tu nombre?: ")
    user = user.capitalize()
    edad = int(input(f"Cual es tu edad {user}?: "))
    if edad < 18:
        print(f"Vaya {user}, aun eres menor de edad.")
    else:
        print(f"Vaya {user}, eres mayor de edad.")


if __name__ == "__main__":
    run()