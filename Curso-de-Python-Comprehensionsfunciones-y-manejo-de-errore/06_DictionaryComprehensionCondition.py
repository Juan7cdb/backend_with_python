# Forma 
# {key:value for variable in iterable if condition}
import random
countries = ["Col", "Ven", "Arg", "Bra"]
populations = {country : random.randint(1, 101) for country in countries}
print(populations)

# Dictionary comprehension condition
# {key:value for (key:value) in iterable.item() if condition}
result = {country : population for (country, population) in populations.items() if population > 50}
print(result)


# Ejemplo 2
text = "Hola, soy Juan"
unique = {element : element.upper() for element in text if element in "aeiou"}
print(unique)

# Ejemplo contando cantidad de un caracter de cada item del diccionary
text = "Hola, soy Juan"
unique = {element : text.count(element) for element in text if element in "aeiou"}
print(unique)
print("-" * 10)


# Forma complegidad algoritmica O(1):
documents = ["Hola mundo, me encanta Python",
            "El mundo de JavaScript es mejor",
            "Python es el lenguaje mas versatil del mundo",
            "Python dominara el mundo porque maneja machine learning y data science",
            "TypeScript remplazara a JavaScript",
            "Java es la vieja confiable del backend",
            "PHP ya no existe"]

index = {}
for i, doc in enumerate(documents):
  for word in doc.split():
    if word not in index:
      index[word] = [i]
    else:
      index[word].append

result = index["Java"]
for i in result:
  print(documents[i])
