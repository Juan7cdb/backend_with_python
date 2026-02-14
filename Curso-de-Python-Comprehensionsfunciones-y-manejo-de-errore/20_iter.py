for i in range(1, 11):
  print(i)


my_iter = iter(range(1, 11))
print(my_iter)


#Con in uterador podemos controlar de forma manual como se ejecuta el codigo

my_iter = iter(range(1, 11))
print(my_iter)

print(next(my_iter)) #Va uno a uno (manualmente) cada iterador, generando progresivamente 

#Es importante para leer archivos uno a uno para ser mas faciles

#debemos tener en cuenta que cuando llege al limite se genera una excepcion o errror llamado StopIteration cuando llega al limite