import csv


def read_csv(path):
  with open(path,"r") as csv_proyect2:
    database = csv.reader(csv_proyect2, delimiter=",")
    header = next(database)
    data = []
    for i in database:





def read_csv(path):
  with open(path, "r") as csv_final_proyect:
    database = csv.reader(csv_final_proyect, delimiter=",")
    header = next(database)
    data = []
    for row in database:
      country = zip(header, row)
      country_dict = {key: value for key, value in country}
      data.append(country_dict)
    return data


if __name__ == "__main__":
  data = read_csv("./app/data.csv")
  print(data[0])