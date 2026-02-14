# Se refiere al alcance que tiene una variable a nivel del codigo, funciones y demas.abs

price = 100 # Global Scope
print(price)

def increment():
  price = 200 # Local Scope
  result = price + 10 # Local Scope
  print(result)
  return result

print(price)
price2 = increment()
print(price2)