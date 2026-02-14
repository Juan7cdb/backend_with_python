#El open de un archivo por defecto trae SOLO permisos de lectura ("r" read)
with open("./text.txt") as file:
  for line in file:
    print(line)

#Si queremos escribir en este archivo debems tener permiso de escritura ("w" write)
with open("./text.txt", "w") as file:
  for line in file:
    print(line)
  file.write("Nueva linea en este archivo")


#Para darle permiso de escritura y lectura se da "r+"
with open("./text.txt", "r+") as file:
  for line in file:
    print(line)
  file.write("nueva linea en este archivo")

#Para hacer una nueva linea de texto debemos poner al final (\n)
with open("./text.txt", "r+") as file:
  for line in file:
    print(line)
  file.write("nueva linea en este archivo\n")

#El permiso "w+" no respeta lo que hay en  el archivo, vamos a tener lectura y escritura PERO vamos a SOBRE-ESCRIBIR en el archivo, reemplazando lo que habia
with open("./text.txt", "w+") as file:
  for line in file:
    print(line)
  file.write("nueva linea en este archivo\n")

#Existen otros comandos como:
  
# r -> abre un archivo solo para lectura. El puntero al archivo esta localizado al comienzo del archivo. Este es el modo predeterminado de la función.
# rb -> abre un archivo solo para lectura en formato binario. El puntero al archivo esta localizado al comienzo del archivo. Este es el modo predeterminado de la función.
# r+ -> abre un archivo para escritura y lectura. El puntero del archivo está localizado al comienzo del archivo.
# w -> abre un archivo solo para escritura. Sobreescribe el archivo si este ya existe. Si el archivo no existe, crea un nuevo archivo para escritura.
# wb -> abre un archivo solo para escritura en formato binario. Sobreescribe el archivo si este ya existe. Si el archivo no existe, crea un nuevo archivo para escritura.
# w+ -> abre un archivo para escritura y lectura. Sobreescribe el archivo si este ya existe. Si el archivo no existe, crea un nuevo archivo para escritura.
# a -> abre un archivo para anexo. El puntero del archivo esta al final del archivo si este existe. Es decir, el archivo está en modo anexo. Si el archivo no existe, crea un nuevo archivo para escritura.
# “x”	Crear: Crea un archivo en especifico, devuelve un error si este no es valido.
# “t”	texto: Valor por defecto, devuelve el resultado como tipo texto.
# “b”	Binario: Devuelve el valor de tipo binario (por ejemplo imágenes)