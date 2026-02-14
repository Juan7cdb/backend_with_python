# Ejemplo de como usar map en diccionarios

items = [
  {
    "producto": "camisa",
    "price": 100 
  },
  {
    "producto": "pantalon",
    "price": 300
  },
  {
    "producto": "zapatos",
    "price": "200"
  }
]


prices = list(map(lambda item: item["price"], items))
print(prices)


# Ejemplo 2
# Agregar un atributo nuevo
# Lambda funtion no sirve porque se necesitan más de 2 lineas

def add_taxes(item):
  item["taxes"] = item["price"] * .19
  return item


new_items = list(map(add_taxes, items))
print(new_items)
print(items)

# Map no modifica el estado original sino que crea uno nuevo