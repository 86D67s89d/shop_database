from tui import csv
from tui import admin

def del_usr():
    csv.show_csv('accs.csv')
    rq = int(input("Выберите пользователя на удаление: "))
    if (rq != 1):
        with open("accs.csv", 'r') as f:
            acc_list = f.read().split('\n')
        with open("accs.csv", 'w') as fd:
            del acc_list[rq-1]
            fd.write('\n'.join(acc_list))
        admin.admin()
    else:
        raise ValueError('Невозможно удалить главного администратора!')