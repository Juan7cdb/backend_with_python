def get_population():
  keys = ["Col", "Bol"]
  values = [1500, 231]
  return keys, values

#Los modulos pueden tener clases, muy importante para programacion orientada a objetos

def population_by_country(data, country):
  result = list(filter(lambda item: item["country"] == country, data))
  print(result)


def growth_population_year(country_dict):
  population_dict = {
    "2022": int(country_dict["2022 Population"]),
    "2020": int(country_dict["2020 Population"]),
    "2015": int(country_dict["2015 Population"]),
    "2010": int(country_dict["2010 Population"]),
    "2000": int(country_dict["2000 Population"]),
    "1990": int(country_dict["1990 Population"]),
    "1980": int(country_dict["1980 Population"]),
    "1970": int(country_dict["1970 Population"]),
  }
  labels = population_dict.keys()
  values = population_dict.values()
  return labels, values