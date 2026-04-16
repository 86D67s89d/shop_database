import os
from tui import csv

def customer():
    if(os.path.exists('prod.csv') == False):
        print("На данный момент, отсутствуют продукты. Приходите снова!")
        return
    else:
        print("Доступны следующие продукты для покупки:")
        csv.show_csv('prod.csv')