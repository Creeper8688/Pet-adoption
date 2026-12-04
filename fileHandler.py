import csv

def load_pets():
    pets = []

    with open("pets.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            pets.append(row)

    return pets

def load_adopters():
    adopters = []

    with open("adopters.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            adopters.append(row)

    return adopters
