set_1 = {"col", "mex", "bol"}
set_2 = {"pe", "bol"}


# Unión de elementos
# Se unen los 2 conjuntos PERO los elementos en común solo se ponen una vez. Se puede hacer de estas 2 formas:
set_union = set_1 | set_2
print(set_union)

set_union = set_1.union(set_2)
print(set_union)


# Intercepcion de elementos
# Muestra los elementos en comun entre los 2 conjuntos, se puede hacer de 2 formas:
set_interception = set_1.intersection(set_2)
print(set_interception)

set_interception = set_1 & set_2
print(set_interception)


# Diferencia de elementos
# Muestra los elementos del primer conjunto restando los elementos del segundo conjunto, se puede hacer de estas 2 maneras:
set_difference = set_1.difference(set_2)
print(set_difference)

set_difference = set_1 - set_2
print(set_difference)


# Diferencia simetrica de los elementos
# El resultado de esto quitar los elementos en común entre los 2 conjuntos, se puede hacer de estas maneras:
set_SymmetricDifference = set_1.symmetric_difference(set_2)
print(set_SymmetricDifference)

set_SymmetricDifference = set_1 ^ set_2
print(set_SymmetricDifference)