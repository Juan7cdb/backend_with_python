# Los parametros de la funcion pueden tener un valor base o predeterminado que puede cambiar luego según requiera el codigo

def find_volume(length = 1,width = 1,depth = 1):
  return length * width * depth

result = find_volume()
print(result)

result2 = find_volume(10, 20, 3)
print(result2)

result3 = find_volume(width=10)
print(result3)

# El return puede returnar más cosas aparte de los parametros poniendole una coma luego, el resultado será una TUPLA
# Ejemplo

def multiplicacion(length = 1,width = 1,depth = 1):
  return length * width * depth, " Es el resultado"
result4 = multiplicacion()
print(result4)
print(result4[1])