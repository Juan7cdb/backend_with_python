# Las funciones siempre reciben argumentos

# def <name-funtion>(<parameters>):
#   <Code> ...

def my_print(text):
  print("This is my simple funtion print")
  print("My second print")
  print(text * 2)

my_print("This is a text")
my_print("Second example")

# Cuando se llama una función esta ejecuta solo el bloque de codigo interno (comportamiento)

# Ejemplo:

a = 10
b = 4
c = a + b

def suma(a, b):
  print(a + b)
  my_print(a + b)

suma(1, 5)
suma(10, 4)

# Sirve mucho para reciclar codigo y que el codigo fuente no sea tan extenso.