# Forma de hacerlo
# {key:value for var in iterable}

# Forma común
dict = {}
for i in range (1, 11):
  dict[i] = i * 2
print (dict)


#Dictionary comprehension
dict2 = {i : i * 2 for i in range (1, 11)}
print(dict2)


# Ejemplo 2
import random
countries = ["Col", "Mex", "Bol", "Pe"]
population = {}

for country in countries:
  population[country] = random.randint (1, 101)
print(population)

population2 = {country : random.randint (1, 101) for country in countries}
print(population2)

#Ejemplo 3
# Funcion zip nos ayuda a unir 2 listas
name = ["Luis", "Nico", "Zule"]
age = [22, 25, 24]
dict3 = list(zip(name, age))

print(dict3)

new_dict = {name: age for (name, age) in zip(name, age)}
print(new_dict)