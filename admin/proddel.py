from tui import csv
from tui import admin

def del_prod():
    csv.show_csv('prod.csv')
    rq = int(input("Выберите продукт на удаление: "))
    with open("prod.csv", 'r') as f:
        prod_list = f.read().split('\n')
    with open("prod.csv", 'w') as fd:
        del prod_list[rq-1]
        fd.write('\n'.join(prod_list))
    admin.admin()