# Este es el orden adecuado para hacer un list comprehension:
# element for element in iterable
# Ej: i for i in range(1, 11)

# Forma comun
number = []
for element in range (1, 11):
  number.append(element)
print(number)

# Forma list comprehension
numbers = [i for i in range (1, 11)]
print(numbers)


# Ejemplo 2
number2 = []
for element in range (1, 11):
  number2.append(element * 2)
print(number2)

numbers2 = [i *2 for i in range (1, 11)]
print(number2)


# List comprehension con una condicion
number3 = []
for i in range (1, 11):
  if i % 2 == 0:
    number3.append(i * 2)
print(number3)

numbers3 = [i * 2 for i in range (1, 11) if i % 2 == 0]
print(numbers3)


# Lis comprehension con multiples condiciones 
# (and)
number4 = []
for i in range (1, 11):
  if i % 2 == 0 and i * 2 < 15:
    number4.append(i * 2)
print(number4)

numbers4 = [i * 2 for i in range (1, 11) if i % 2 == 0 and i * 2 < 15]
print(numbers4)


# (or)
number5 = []
for i in range (1, 11):
  if i % 2 == 0 or i * 2 < 15:
    number5.append(i * 2)
print(number5)

numbers5 = [i * 2 for i in range (1, 11) if i % 2 == 0 or i * 2 < 15]
print(numbers5)