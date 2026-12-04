from file_handler import load_pets
import csv
from csv import writer

pets = load_pets()

def view_pets():
    print(
        f"{'ID':<6}"
        f"{'Name':<12}"
        f"{'Species':<10}"
        f"{'Age':<6}"
        f"{'Size':<10}"
        f"{'Energy':<8}"
        f"{'Status':<10}"
    )

    print("-" * 62)

    for pet in pets:
        print(
            f"{pet['ID']:<6}"
            f"{pet['Name']:<12}"
            f"{pet['Species']:<10}"
            f"{pet['Age']:<6}"
            f"{pet['Size']:<10}"
            f"{pet['Energy']:<8}"
            f"{pet['Status']:<10}"
        )

def add_pets(): #Test input: test, test, test, 1, test, 1
    data = input(
    "Enter ID, Name, Species, Age, Size, Energy"
    )
    
    record = [item.strip() for item in data.split(",")]
    checker = (
        record[3].isdigit()
        and record[5].isdigit()
        and record[0] not in pets
        and record[1] != ''
    )
    
    if len(record) == 6 and checker == True:
        record.append("Available")
        with open("pets.csv", "r") as file:
            content = file.read()

        if content and not content.endswith("\n"):
            with open("pets.csv", "a") as file:
                file.write("\n")
                
        with open("pets.csv", "a", newline='') as file:
            writer_obj = writer(file)
            writer_obj.writerow(record)
        print("Record added.")
    else:
        print("Error! Please check README.txt for a list of common errors.")

def searchPets():
    print('Coming soon')

def find_pet_by_id():
    print('Coming soon')
