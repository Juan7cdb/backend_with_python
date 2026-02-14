import utils


data = [
    {
      "country": "Colombia",
      "population": "56.000.000"
    },
    {
      "country": "Peru",
      "population": "32.000.000"
    },
    {
      "country": "Brasil",
      "population": "213.000.000"
    },
    {
      "country": "Argentina",
      "population": "72.000.000"
    },
    {
      "country": "Bolivia",
      "population": "12.000.000"
    },
  ]


def run():
  keys, values = utils.get_population()
  print(keys, values)
  
  country = input("Que país quieres consultar:  ")
  country = country.capitalize()
  result = utils.population_by_country(data, country)
  print(result)


#Si ejecutamos main.py de la manera actual no se va a ejecutar nada porque no hay que la controle o controle la ejecucion

#Para manejar una dualidad y se pueda ejecutar main.py sin que lo llamen o dpeneda de un archivo se hace de la siguiente manera

#Esto dice que si es ejecutado desde la terminal pues que se ejecute run()
if __name__ == "__main__":
  run()