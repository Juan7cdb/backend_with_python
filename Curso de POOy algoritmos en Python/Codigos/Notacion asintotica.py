# Ley de la suma

def f(n):
    for i in range(n):
        print(i) 
        
    for i in range(n):
        print(i)
        
# O(n) + O(n) = O(n + n) = O(2n) = O(n)
# La función crece en big O on (n)


#Ley de la multiplicacion

def f(n):
    for i in range(n):
        for j in range(n):
            print(i, j)
            
# O(n) * O(n) = O(n * n) = O(n**2)
#Crecimiento cuadratico de tiempo


#Recursividad multiple (Algoritmo de fibonnaci)

def fibonacci(n):
    if n == 0 or n == 1:
        return 1
    
    return fibonacci(n - 1) + fibonacci(n - 1)

# O(2**n)
#Significa que el crecimiento de tiempo es exponencial en este codigo


#ESTO ES MUY IMPORTANTE PORQUE SI MIRAMOS LOS PATRONES
#PODEMOS IDENTIFICAR QUE TANTO DEMORARA EN REALIZARSE UN PROCESO
#EN NUESTRO ALGORITMO, SI HAY LOOP DENTRO DE LOOP COMO EN LA MULTIPLICACION
#EL TIEMPO SE VA A DUPLICAR. SI HAY LOOP SIMPLES EL TIEMPO ES LINEAL