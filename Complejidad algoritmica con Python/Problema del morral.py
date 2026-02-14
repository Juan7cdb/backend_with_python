def morral(tamaño_morral, pesos_elementos, valores_elementos, indice):
    
    #Caso base, si no tengo elementos o ya se lleno el morral, ya no puedo seguir
    if indice == 0 or tamaño_morral == 0:
        return 0
    
    #Si el peso del un elemento es mayor que morral no puedo meterlo, chequeamos el siguiente elemento
    if pesos_elementos[indice - 1] > tamaño_morral:
        return morral(tamaño_morral, pesos_elementos, valores_elementos, indice - 1)
    
    #Si me queda espacio en el morral y en peso del elemento cabe en el tamaño del morral, debemos toar una decision: Meterlo o no segun la sumatoria de valores
    return max(valores_elementos[indice - 1] + morral(tamaño_morral - pesos_elementos[indice - 1], pesos_elementos, valores_elementos, indice - 1),
               morral(tamaño_morral, pesos_elementos, valores_elementos, indice - 1))


if __name__ ==  "__main__":
    valores_elementos = [60, 100, 120]
    pesos_elementos = [10, 20, 30]
    tamaño_morral = 40
    indice = len(valores_elementos)
    
    resultado = morral(tamaño_morral, pesos_elementos, valores_elementos, indice)
    print(resultado)