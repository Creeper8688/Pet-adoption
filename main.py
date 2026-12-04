import login as l

while True:
    user = l.login()

    if user is None:
        break

    show_menu(user)
