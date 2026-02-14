import matplotlib.pyplot as plt


def gerenate_bar_chart():
  labels = ["a", "b", "c"]
  values = [100, 200, 80]
  fig, ax = plt.subplots()
  ax.bar(labels, values)
  plt.show()


if __name__ == "__main__":
  gerenate_bar_chart()

#El ax significa los valores o donde se ubicaran en la grafica

#Recurdar siempre poner subplots y que se llama matplotlib.pyplot as plt


#Para generar datos dinamicos se hace de la siguiente manera:

import matplotlib.pyplot as plt


def gerenate_bar_chart(labels, values):
  fig, ax = plt.subplots()
  ax.bar(labels, values)
  plt.show()

#De esta manera es como normalmente se realizara en codigo ya que los datos son dinamicos

#Para interumpir un programa desde la terminal es ctrl + c ó en mac command + c


#Generando grafico circular o tipo torta
def gerenate_bar_proyect(labels, values):
  fig, ax = plt.subplots()
  ax.bar(labels, values) #El ax.bar nos hace que los graficos sean en tipo barra
  plt.show()


def generate_pie_chart(labels, values):
  fig, ax = plt.subplots()
  ax.pie(values, labels = labels) #Se debe indicar directamente el label
  ax.axis("equal") #Vamos a decirle que sea centrica
  plt.show()


if __name__ == "__main__":
  labels = ["a", "b", "c"]
  values = [100, 40, 800]
  gerenate_bar_chart(labels, values)