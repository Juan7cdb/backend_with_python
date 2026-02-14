def run():
    contador_externo = 0
    contador_interno = 0

    while contador_externo < 11:
        while contador_interno < 21:
            print(contador_externo, contador_interno)
            contador_interno += 1
            if contador_interno >= 5:
                break

        contador_externo += 1
        contador_interno = 0


if __name__ == "__main__":
    run()