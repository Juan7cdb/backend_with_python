def primera_letra(lista_palabras):
    primera_letra = []

    for palabra in lista_palabras:
        assert type(palabra) == str, f"{palabra} no es una palabra."
        assert len(palabra) > 0, "Por favor pon una palabra"

        primera_letra.append(palabra[0])
    
    return primera_letra