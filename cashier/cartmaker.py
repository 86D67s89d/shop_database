import os
from datetime import datetime
import csv
from tui import cashier
from database import reciepts
def make_cart():
    if(os.path.exists('prod.csv')):
        rq = ""
        prod_list = []
        while (rq != 'n'):
            prodID = int(input("Введите № продукта: "))
            prodQuant = int(input("Введите количество продукта: "))
            rq = input("Хотите добавить еще один продукт? (y/n) ")
            prod_list.append([(str)(datetime.now()) + ';' + (str)(prodID) + ';' + (str)(prodQuant) + '\n'])
            r = csv.reader(open('prod.csv', encoding="utf-8"), delimiter=';')
            prodb = list(r)
            prodb[prodID-1][3] = (str)((int)(prodb[prodID-1][3]) - prodQuant)
            with open('prod.csv', 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file, delimiter=';')
                writer.writerows(prodb)
        print("Завершение добавления продукта(-ов)")
        print("Итого: " + (str)((float)(prodb[prodID-1][2]) * prodQuant) + " рублей")
        for product in prod_list:
            with open('reciept.csv', 'a', encoding="utf-8") as file:
                file.write((str)(datetime.now()) + ';' + (str)(prodID) + ';' + (str)(prodQuant) + ';' + (str)((float)(prodb[prodID-1][2]) * prodQuant) + '\n')
        cashier.cashier()
    else:
        reciepts.create_reciept_db()
        make_cart()