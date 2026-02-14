# El docstring o la documentación está dividido en tres partes importantes que son las siguientes:

# 1) Descripción clara y concisa de la función y su funcionamiento
# 2) Se agrega la descripción de los diferentes parámetros, su tipo, su nombre y que es lo que se espera de esos parámetros
# 3) Se agrega que es lo que devuelve nuestra función

def suma(a, b):
    """Suma los valors a y b

    param int a cualquier entero
    param int b cualquier entero
    return sumatoria de a y b
    """
    total = a + b
    return total