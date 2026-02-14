# Reduce, reduce los elementos de una lista en un unico valor

import functools

numbers = [1, 2, 3, 4]

result = functools.reduce(lambda counter, item: counter + item, numbers)
print(numbers)
print(result)


#Para entender lo que ocurre vasmo a hacer lo siguiente

def accum(counter, item):
  print("counter => ", counter)
  print("item =>", item)
  return counter + item


result = functools.reduce(accum, numbers)
print(result)