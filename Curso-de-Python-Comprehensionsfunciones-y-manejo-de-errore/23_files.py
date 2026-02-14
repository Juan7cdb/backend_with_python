#De esta maneratraemos un aschivo que puede ser txt o csv para tablas, donde python es excelente para manejar tablas de datos

file = open("./text.txt")
print(file.read())

#Para leer linea por linea de forma manual usaremos .readline()
print(file.readline())
print(file.readline())
print(file.readline(3)) #De esta manera muestra hasta que caracter va a traer de una linea

#Es de buena pactrica cerrar el archivo con .close(), no mantiene el archivo abierto, cuidamos la integridad del archivo y eliminamos memoria
file.close()

#Se puede trabaja r tambie con for
file = open("./text.txt")

for line in file:
  print(line)

file.close()

#Hay una intrucción que hace que lo abra y al final automaticamente se cierra y es with opne(

with open("./text.txt") as file:
  for line in file:
    print(line)
# De esta manera se cierra el archivo automaticamente una vez termine de ejecutarse el codigo interno

#Esta forma (con with) es lo que se debe hacer!