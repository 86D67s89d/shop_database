from roles import roles
from argon2 import PasswordHasher
from tui import admin

ph = PasswordHasher()

def add_usr():
    rq = ""
    while (rq != 'n'):
        usrRole = input("Введите роль (admin, cashier)): ")
        usrName = input("Введите лоигн: ")
        usrPwd = input("Введите пароль (Реккомендуется иметь сложный пароль, для предотвращения взломов): ")
        rq = input("Хотите добавить еще одного пользователя? (y/n) ")
        with open('accs.csv', 'a') as file:
            file.write((str)((int)(roles.Role.Administrator if usrRole == "admin" else roles.Role.Cashier)) + ';' + usrName + ';' + ph.hash(usrPwd) + '\n')
    print("Завершение добавления аккаунта(-ов)")
    admin.admin()