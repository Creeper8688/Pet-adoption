import csv
import menus as m

def login():
    attempts = 0

    with open("staff.csv", "r") as file:
        reader = csv.DictReader(file)
        staff_data = list(reader)
        
    loginSuccess = False
    role = None

    while attempts < 3 and not loginSuccess:
        print(f'You have {3 - attempts} attempts left')

        usernameInput = input('Please enter your username: ')
        passwordInput = input('Please enter your password: ')

        for row in staff_data:
            if (row["Username"].lower() == usernameInput.lower()
                    and row["Password"] == passwordInput):
                login_success = True
                role = row["Role"]
                break

        if loginSuccess:
            print(f"Login successful! Role: {role}")

            if role == 'Staff':
                m.staff_menu()
            else:
                m.manager_menu()
        else:
            print("Invalid username or password.")
            attempts += 1

    if not login_success:
        print("You have run out of attempts.")
