import os
from tui import csv
from tui import main
from cashier import cartmaker
def cashier():
    if(os.path.exists('prod.csv') == False):
        print("Отсутсвуют продукты! Свяжитесь с администратором.")
        return
    else:
        csv.show_csv('prod.csv')
        print("1. Собрать корзину и оплатить")
        print("2. Выход")
        rq = int(input("> "))
    
        match rq:
            case 1:
                cartmaker.make_cart()
            case 2:
                main.main_sc()
            case _:
                raise ValueError('Выбрана неправильная команда!')