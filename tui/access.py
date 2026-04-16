from roles import roles
from sec import checker
import customer

def access(role):
    match role:
        case role.Administrator:
            login = input("Введите логин: ")
            password = input("Введите пароль: ")
            checker.acc_chk(login, password, roles.Role.Administrator)
        case role.Cashier:
            login = input("Введите логин: ")
            password = input("Введите пароль: ")
            checker.acc_chk(login, password, roles.Role.Cashier)
        case role.Customer:
            print("Базовый доступ покупателя")
            customer.customer()
        case _: 
            raise ValueError('Выбрана неправильная роль!')