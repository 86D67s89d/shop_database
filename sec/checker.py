from argon2 import PasswordHasher
from roles import roles
import csv
from tui import admin
from tui import cashier
from tui import access
ph = PasswordHasher()

def acc_chk(login, pwd, role):
    accounts = []
    with open('accs.csv', 'r') as file:
        reader = csv.reader(file, delimiter=';')
        for row in reader:
            accounts.append(row)

    for account in accounts:
        if login in account[1]:
            if (ph.verify(account[2], pwd)):
                if ((int)(role) == (int)(account[0])):
                    match role:
                        case roles.Role.Administrator:
                            admin.admin()
                        case roles.Role.Cashier:
                            cashier.cashier()
                    return
                else:
                    print("Отсутствует доступ к функциям данной роли!")
                    return
            else:
                print("Неправильный пароль")
    print("Неправильный логин")
    access.access(role)