import json
from functools import reduce

f = open ("projetos/aquarium.json", encoding = "utf8")

data_aquarium = json.load(f)
animals = data_aquarium["data"]

def pickanimal_type(animal):
    return animal["type"], 1



type_animals = list(map(pickanimal_type, animals))

print (type_animals)