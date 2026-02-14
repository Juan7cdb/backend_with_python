# Big O notation

# Crecimiento lineal, el tiempo crece linealmente frente a n
# O(n) + O(n) = O(n + n) = O(2n) = O(n)
def f(n):
    for i in range(n): # Big O
        print(i)
        
    for i in range(n): # Big O
        print(i)
        

# Crecimiento cuadratico        
# O(n) + O(n * n) = O(n + n**2) = O(n**2)
def f2(n2):
    for i in range(n2):
        print(i)
        
    for i in range(n2 * n2):
        print(i)
    

# Crecimiento exponencial, principalmente en gasta un tiempo absurdo en llamadas recursivas
# O(n) * O(n) = O(n * n) = O(n**2)
def f3(n3):
    for i in range(n3):
        for j in range(n3):
            print(i, j)
            

# Crecimiento exponencial, recursividad multiple
# O(2**n)
def fibonacci(n):
    if n == 0 or n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)