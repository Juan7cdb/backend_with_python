articulos = [
    {
        "articulo": "Articulo 1",
        "peso del articulo": 10,
        "valor del articulo": 100
    },{
        "articulo": "Articulo 2",
        "peso del articulo": 20,
        "valor del articulo": 200
    },{
        "articulo": "Articulo 3",
        "peso del articulo": 5,
        "valor del articulo": 150
    },{
        "articulo": "Articulo 4",
        "peso del articulo": 6,
        "valor del articulo": 90
    },{
        "articulo": "Articulo 5",
        "peso del articulo": 7,
        "valor del articulo": 40
    },
]


def morral(tamaño_morral, articulos, indice):
    if indice == 0 or tamaño_morral == 0:
        return 0
    
    if articulos[indice]["peso del articulo"] > tamaño_morral:
        return morral(tamaño_morral, articulos, indice - 1)
    
    return max(articulos[indice]["valor del articulo"] + morral(tamaño_morral - articulos[indice]["peso del articulo"], articulos, indice - 1), morral(tamaño_morral, articulos, indice - 1))


if __name__ == "__main__":
    tamaño_morral = int(input("Cuantos Kg aguanta tu maleta: "))
    indice = len(articulos) - 1
    resultado = morral(tamaño_morral, articulos, indice)
    print(f"La valor de los articulos robados es de: $ {resultado}")