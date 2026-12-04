import pets as p
import adopters as a
import matching as mat
import fees as f
import reports as r

def staff_menu():
    menu = {
        "1": p.view_pets,
        "2": p.add_pets,
        "3": p.search_pets,
        "4": a.view_adopters,
        "5": a.add_adopter,
        "6": a.search_adopters,
        "7": mat.match_adopter,
        "8": f.work_out_fee,
        "9": a.record_adoption
    }

    while True:
        print("\n=== STAFF MENU ===")
        print("1. View Pets")
        print("2. Add Pet")
        print("3. Search Pets")
        print("4. View Adopters")
        print("5. Add Adopter")
        print("6. Search Adopters")
        print("7. Match Adopter")
        print("8. Work Out Fee")
        print("9. Record Adoption")
        print("10. Log Out")

        choice = input("\nEnter an option: ")

        if choice == "10":
            print("Logging out...")
            print('Data saved')
            print('Session over')
            break
        elif choice in menu:
            menu[choice]()
        else:
            print("Invalid option. Please try again.")


def manager_menu():
    menu = {
        "1": p.view_pets,
        "2": p.add_pets,
        "3": p.search_pets,
        "4": a.view_adopters,
        "5": a.add_adopter,
        "6": a.search_adopters,
        "7": mat.match_adopter,
        "8": f.work_out_fee,
        "9": a.record_adoption,
        "10": r.reports_menu
    }

    while True:
        print("\n=== MANAGER MENU ===")
        print("1. View Pets")
        print("2. Add Pet")
        print("3. Search Pets")
        print("4. View Adopters")
        print("5. Add Adopter")
        print("6. Search Adopters")
        print("7. Match Adopter")
        print("8. Work Out Fee")
        print("9. Record Adoption")
        print("10. Reports")
        print("11. Log Out")

        choice = input("\nEnter an option: ")

        if choice == "11":
            print("Logging out...")
            break
        elif choice in menu:
            menu[choice]()
        else:
            print("Invalid option. Please try again.")
