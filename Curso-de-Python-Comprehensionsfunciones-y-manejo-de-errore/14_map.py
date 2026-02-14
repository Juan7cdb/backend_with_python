# map function
# Es una de las funciones mas usadas

numbers = [1, 2, 3, 4]

numbers2 = []
for i in numbers:
  numbers2.append(i * 2)

print(numbers)
print(numbers2)

# Estilo map funtion

numbers_map = [1, 2, 3, 4]

numbers_map2 = list(map(lambda i: i * 2, numbers_map))
print(f"Esto es con map function {numbers_map2}")
# Con una sola linea de codigo hicimos todo lo anterior

# Ejemplo

list1 = [1, 2, 3, 4]
list2 = [5, 6, 7]
print(f"esta es la lista 1 {list1}")
print(f"esta es la lista 2 {list2}")

result = list(map(lambda x, y: x + y, list1, list2))
print(f"Este es el reslutado de una map fuction entre la lista 1 y la lista 2 {result}")