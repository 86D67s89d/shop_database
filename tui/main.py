from roles import roles
from tui import access

# Main screen
def main_sc():
    print("Добро пожаловать в магазин. Выберите роль: ")
    print("1. Покупатель")
    print("2. Кассир")
    print("3. Администратор")
    rq = int(input("> "))
    
    match rq:
        case 1:
            access.access(roles.Role.Customer)
        case 2:
            access.access(roles.Role.Cashier)
        case 3:
            access.access(roles.Role.Administrator)
        case _:
            raise ValueError('Выбрана неправильная роль!')