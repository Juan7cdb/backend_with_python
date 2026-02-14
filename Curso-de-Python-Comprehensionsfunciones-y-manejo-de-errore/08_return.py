# Esta función nos ayuda  retornar un parametro luego del codigo desarrolladon en una función

suma = 0
for x in range(1, 5):
  suma += x
print(suma)

# La función
def suma_with_range(min, max):
  suma = 0
  for i in range(min, max):
    suma += i
  print(suma)

suma_with_range(1, 10)
suma_with_range(20, 30)
suma_with_range(1, 100)


# Las funciones pueden retornar un valor y luego que el programa la reutilice

def suma_with_range(min, max):
  suma = 0
  for i in range(min, max):
    suma += i
  return suma

result = suma_with_range(1, 10)
print(result)

result_2 = suma_with_range(result, 10000)
print(result_2)