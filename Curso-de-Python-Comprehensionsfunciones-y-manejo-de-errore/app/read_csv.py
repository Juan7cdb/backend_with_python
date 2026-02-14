#Esta es la forma en la que un CSV se lee en un array

import csv

def read_csv(path):
  with open(path, "r") as csv_file:
    reader = csv.reader(csv_file, delimiter=",")
    for line in reader:
      print("***" * 5)
      print(line)

if __name__ == "__main__":
  read_csv("./app/data.csv")

#Para transformar en una lista con diccionarios que ayuda a la busqueda y lectura de información  
import csv

def read_csv(path):
  with open(path, "r") as csv_file:
    reader = csv.reader(csv_file, delimiter=",")
    header = next(reader)
    data = []
    for line in reader:
      iterable = zip(header, line)
      country_dict = {key: value for key, value in iterable}
      data.append(country_dict)
    return data

if __name__ == "__main__":
  data = read_csv("./app/data.csv")
  print(data)