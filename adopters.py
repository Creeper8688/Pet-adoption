from file_handler import load_adopters
import csv
from csv import writer

adopters = load_adopters()

def view_adopters():
    print(
        f"{'ID':<6}"
        f"{'Name':<12}"
        f"{'Wants':<10}"
        f"{'Home':<6}"
        f"{'Activity':<10}"
        f"{'Experience':<8}"
    )

    print("-" * 62)

    for adopter in adopters:
        print(
            f"{adopter['ID']:<6}"
            f"{adopter['Name']:<12}"
            f"{adopter['Wants']:<10}"
            f"{adopter['Home']:<6}"
            f"{adopter['Activity']:<10}"
            f"{adopter['Experience']:<8}"
        )

def add_adopter(): #Test input: test, test, test, test, test, test
    checker = True
    data = input("Enter ID, Name, Wants, Home, Activity, Experience:")
    
    record = [item.strip() for item in data.split(",")]

    for adopter in adopters:
        if record[0] == adopter['ID']:
            checker = False
        elif record[1] == '':
            checker = False
    
    if len(record) == 6 and checker == True:
        with open("adopters.csv", "r") as file:
            content = file.read()

        if content and not content.endswith("\n"):
            with open("adopters.csv", "a") as file:
                file.write("\n")
                
        with open("adopters.csv", "a", newline='') as file:
            writer_obj = writer(file)
            writer_obj.writerow(record)
        print("Record added.")
    else:
        print("Error: Please enter exactly 6 values separated by commas.")

def search_adopters():
    print('Coming soon')
def find_adopter_by_id():
    print('Coming soon')
def record_adoption():
    print('Coming soon')
