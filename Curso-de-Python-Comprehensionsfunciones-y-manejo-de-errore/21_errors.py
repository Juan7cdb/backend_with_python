#Tipos de errores y ejemplos.

#Cada que hay un error el programa se termina justo donde esta el error y NO continua


#SyntaxError = Error de escritura, cuando no se escribe bien el codigo
print(0 / 0))

#ZeroDivisionError = Cuando se divide en 0
print(0 / 0))

#NameError = Cuando declaramos una variable que no existe
print(total)

#Assert = Sirve para verificar errores y nos muestra cual es la funcion que no esta sirviendo como deberia.abs
#Es muy bueno para hacer disciplina como prubas unitarias (testing)
suma = lambda x, y: x + (y * 2)
assert suma(2, 2) == 4
print("Hola")

#Propias restricciones, generar errores propios o a nuestra manera, se hace con:
#raise Exception()
age = 10 
if age < 18:
  raise Exception("No se permite menores de edad") 

#Existen muchos más errores como:

# 1. ArithmeticError = Se genera cuando se produce un error en los cálculos numéricos
# 2. AssertionError = Se genera cuando falla una declaración de afirmación
# 3. AttributeError	= Se genera cuando falla la asignación o la referencia de atributo
# 4. Exception	= Clase base para todas las excepciones
# 5. EOFError	= Se genera cuando el método input() alcanza una condición de “fin de archivo” (EOF)
# 6. FloatingPointError	= Se genera cuando falla un cálculo de punto flotante
# 7. GeneratorExit = Se genera cuando se cierra un generador (con el método close())
# 8. ImportError = Se genera cuando no existe un módulo importado
# 9. IndentationError = Se genera cuando la sangría no es correcta
# 10. IndexError = Se genera cuando no existe un índice de una secuencia
# 11. KeyError = Se genera cuando una clave no existe en un diccionario
# 12. KeyboardInterrupt = Se genera cuando el usuario presiona Ctrl+c, Ctrl+z o Eliminar
# 13. LookupError = Se genera cuando no se pueden encontrar los errores generados
# 14. MemoryError = Se genera cuando un programa se queda sin memoria
# 15. NameError = Se genera cuando una variable no existe
# 16. NotImplementedError = Se genera cuando un método abstracto requiere una clase heredada para anular el método
# 17. OSError = Se genera cuando una operación relacionada con el # 18. sistema provoca un error
# 19. OverflowError = Se genera cuando el resultado de un cálculo numérico es demasiado grande
# 20. ReferenceError = Se genera cuando no existe un objeto de referencia débil
# 21. RuntimeError = Se genera cuando ocurre un error que no pertenece a ninguna expectativa específica
# 22. StopIteration = Se genera cuando el método next() de un iterador no tiene más valores
# 23. SyntaxError = Se genera cuando se produce un error de sintaxis
# 24. TabError = Se genera cuando la sangría consta de tabulaciones o espacios
# 25. SystemError = Se genera cuando se produce un error del sistema
# 26. SystemExit = Se genera cuando se llama a la función sys.exit()
# 27. TypeError = Se genera cuando se combinan dos tipos diferentes
# 28. UnboundLocalError = Se genera cuando se hace referencia a una variable local antes de la asignación
# 29. UnicodeError = Se genera cuando se produce un problema Unicode
# 30. UnicodeEncodeError = Se genera cuando se produce un problema de codificación Unicode
# 31. UnicodeDecodeError = Se genera cuando se produce un problema de decodificación Unicode
# 32. UnicodeTranslateError = Se genera cuando se produce un problema de traducción Unicode
# 33. ValueError = Se genera cuando hay un valor incorrecto en un tipo de datos especificado
# 34. ZeroDivisionError = Se genera cuando el segundo operador en una división es cero