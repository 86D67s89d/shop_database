import os.path
import os
from tui import main
from roles import roles
from argon2 import PasswordHasher

ph = PasswordHasher()

# Admin account init
if(os.path.exists('accs.csv') == False):
    print("Отсутствует администратор")
    print("Создаем аккаунт...")
    open('accs.csv', 'a').close()
    log = input("Введите лоигн: ")
    pwd = input("Введите пароль (Реккомендуется иметь сложный пароль, для предотвращения взломов): ")
    with open('accs.csv', 'a') as file:
        file.write((str)((int)(roles.Role.Administrator)) + ';' + log + ';' + ph.hash(pwd))

main.main_sc()