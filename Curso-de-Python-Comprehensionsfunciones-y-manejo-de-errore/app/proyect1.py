import utils
import read_csv
import charts


def run():
  data = read_csv.read_csv("./app/data.csv")
  country = input("Country = ")
  result = utils.population_by_country(data, country)
  if len(result) > 0:
    country = result[0]
    labels, values = utils.growth_population_year(country)
    charts.gerenate_bar_proyect(labels, values)


if __name__ == "__main__":
  run()