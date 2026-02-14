# Nos ayuda a determinar cual es el mejor algoritmo frente a tiempo de ejecucion y crecimiento
# Nos ayudan a comprar los algoritmos

def f(x):
    respuesta = 0
    
    for i in range(1001): #Este loop corre 1000 veces
        respuesta += 1
        
    for i in range(x): #Este loop va a correr lo que sea x
        respuesta += x
        
    for i in range(x): #Un loop dentro de otro loop que cada vez que recorremos i se recorrera j, es como un 2x
        for j in range(x):
            respuesta +=1
            respuesta +=1
            
    return respuesta #El crecimiento de la funcion va a ser un polinomio 1000 + x + 2x