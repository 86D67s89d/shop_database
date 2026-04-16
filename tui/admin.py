from admin import *
from tui import main

def admin():
    print("Добро пожаловать, администратор. Выберите команду: ")
    print("1. Добавить нового пользователя")
    print("2. Добавить новый продукт")
    print("3. Удалить существующего пользователя")
    print("4. Удалить существующий продукт")
    print("5. Выход")

    rq = int(input("> "))
    
    match rq:
        case 1:
            usradd.add_usr()
        case 2:
            prodadd.add_prod()
        case 3:
            usrdel.del_usr()
        case 4:
            proddel.del_prod()
        case 5:
            main.main_sc()
        case _:
            raise ValueError('Выбрана неправильная команда!')