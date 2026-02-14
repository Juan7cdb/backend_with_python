import matplotlib.pyplot as plt


def gerenate_bar_proyect(keys, values):
  fig, ax = plt.subplots()
  ax.bar(keys, values) #El ax.bar nos hace que los graficos sean en tipo barra
  plt.show()