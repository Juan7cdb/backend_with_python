# Quitar referencia en memoria del diccionario original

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


def add_taxes(item):
  new_items = item.copy() # Con este ajuste se da una nueva lista de verdad
  item["taxes"] = item["price"] * .19
  return item


new_items = list(map(add_taxes, items))
print(new_items)
print(items)