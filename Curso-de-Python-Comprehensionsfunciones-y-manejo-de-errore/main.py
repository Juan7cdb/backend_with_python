# Forma de aprender a importar paquetes y su sintaxis


from pkg.module1 import fun_1, fun_2
from pkg.module2 import fun_3, fun_4


print(fun_1())
print(fun_2())
print(fun_3())
print(fun_4())

# Para trabajar paquetes en versiones anteriores a la 3 de python, debes crear un archivo llamado __init__.py OBLIGATORIAMENTE


import pkg
print(pkg.url)


# Una buena practica para hacer importaciones depende de lo que se escriba en __init__.py (ver 1)

print(pkg.module1.fun_1()) #Se llama namespace