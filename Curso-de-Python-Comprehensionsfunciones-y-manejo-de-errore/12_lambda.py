def increment (x):
  return x + 1


result = increment(10)
print(result)

# Lambda funtion
# lambda argument : expression

increment2 = lambda x : x + 3
result = increment2(20)
print(result)


# Ejemplo 2
full_name = lambda name, last_name: f"Full name is {name.title()} {last_name.title()}"

text = full_name("juan David", " mora camargo")
print(text)


# .title() 
# Pone la primera letra o caracter en mayuscula