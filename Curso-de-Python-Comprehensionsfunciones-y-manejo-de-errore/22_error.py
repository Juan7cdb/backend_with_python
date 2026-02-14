#Manejo de errores
#El manejo de errores nos ayuda a que el programa no quede parado o se caiga cuando se encuentra un error
#La palabra clave es try: y except para capturar el error y manejarlo

try:
  print(0 / 0)

except ZeroDivisionError as error:
  print(error)

print("Hola")

#Est muestra que error ocurre y lo captura para que se ejecute una linea que sea alterna
#Es bueno capturarlos para meterlo en un reporte de errores del sistema

try:
  assert 1!= 1, "1 no es igual a 1"
except AssertionError as error:
  print(error)

#La forma sencilla de manejar los errores es probar el codigo y cuando salta el error, lo copiamos y arreglamos

age = 10
if age < 18:
  raise Exception("Eres menor de edad")
print("Bienvenid@")

try:
  age = 10
  if age < 18:
    raise Exception("Eres menor de edad")
except Exception as error:
  print(error)

#Podemos tener una sentencia y logica este un un solo try y manejando varios errores

try:
  print(0 / 0)
  assert 1!= 1, "1 no es igual a 1"
  age = 10
  if age < 18:
    raise Exception("Eres menor de edad")
  print("Bienvenid@")

except ZeroDivisionError as error:
  print(error)

except AssertionError as error:
  print(error)

except Exception as error:
  print(error)

print("Logrado!")

#En los except puedes poner la logica para que el programa ejecute un codigo para remediar el error o el usuario corrija su error