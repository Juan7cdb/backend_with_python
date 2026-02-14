# Higher Order Funtion

# Las Higher Order Funtion son funciones que reciben como parametro otras funciones o devuelven una funcion

def increment(x):
  return x + 1

def high_order_function(x, func):
  return x + func(x)

result = high_order_function(2, increment)
print(result)


# Se puede hacer lambda en HOF:

increment2 = lambda x: x + 1

high_order_function2 = lambda x, func: x + func(x)

result = high_order_function2(2, increment2)
print(result)

# La lambda nos ayuda a cambiar dinamicamente los parametros y la funcion

result = high_order_function2(2, lambda x: x * 2)
print(result)

result = high_order_function2(2, lambda x: x * 5)
print(result)


# Todo esto es importante en conocimientos avanzados de python porque definimos las fucniones directamente en la misma sintaxis o operación rapidamente sin necesidad de crear los def en varios lugares