import os
from database import products
from tui import admin

def add_prod():
    if(os.path.exists('prod.csv')):
        rq = ""
        while (rq != 'n'):
            prodName = input("Введите название продукта: ")
            prodType = input("Введите тип продукта: ")
            prodPrice = float(input("Введите цену продукта: "))
            prodQuant = int(input("Введите количество продукта: "))
            prodUnit = input("Введите единицу измерения продукта: ")
            rq = input("Хотите добавить еще один продукт? (y/n) ")
            with open('prod.csv', 'a', encoding="utf-8") as file:
                file.write(prodName + ';' + prodType + ';' + (str)(prodPrice) + ';' + (str)(prodQuant) + ';' + prodUnit + '\n')
        print("Завершение добавления продукта(-ов)")
        admin.admin()
    else:
        rq = input("Отсутствет база продуктов. Хотите создать новую (y/n)")
        match rq:
            case 'y':
                products.create_prod_db()
            case 'n':
                admin.admin()