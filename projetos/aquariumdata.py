import json

f = open("projetos/aquarium.json", encoding= "utf8")

data_aquarium = json.load(f)
animals = data_aquarium["data"]

def move_fish(animal):
    if animal["type"] == "fish":
        animal["tank number"] = 42
    return animal

{'data': list(map(move_fish, animals))}

print (animals)