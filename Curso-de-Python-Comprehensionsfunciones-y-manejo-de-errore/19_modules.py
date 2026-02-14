# Este modulo me da informacion del sistema operativo
import sys
print(sys.path) # Muestra la ruta de la maquina donde estoy desarrollando el archivo

# El modulo re significa expresiones regulares, para busquedas más profundas e inteligentes
import re
text = "Mi numero es 312 546 7543, el codigo del pais es 57, mi numero de la suerte es 5"
result = re.findall("[0-9]+",text)
print(result)

# Modulo time sirve para tiempo y fechas
import time
timestamp = time.localtime()
result = time.asctime(timestamp) #Ayuda a poner la hora en formato para humanos 
print(result)

# Modulo importante para manejar diccionarios y listas
import collections

numb = [1, 2, 3, 1, 2, 4, 1 , 5, 2, 3, 4, 1, 2, 3, 5, 6, 5, 5, 5]
counter = collections.Counter(numb)
print(counter)