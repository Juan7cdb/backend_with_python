import utils_final_proyect
import charts_final_proyect
import read_csv_final_proyect


def run():
  data = read_csv_final_proyect.read_csv("./app/data.csv")
  search_country = (input("Que país deseas graficar: ")).capitalize()
  result = utils_final_proyect.population_by_country(data, search_country)
  if len(result) > 0:
    country = result[0]
    keys, values = utils_final_proyect.get_population(country)
    charts_final_proyect.gerenate_bar_proyect(keys, values)


if __name__ == "__main__":
  run()