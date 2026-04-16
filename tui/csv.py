import csv
from roles import roles

def show_csv(fileName):
    with open(fileName, 'r', encoding="utf-8") as file:
        rowLabels = []
        csvList = []
        match fileName:
            case "accs.csv":
                rowLabels = ["№", "Логин", "Пароль", "Роль"]
                loginLabel = rowLabels[1]
                passwordLabel = rowLabels[2]
                roleLabel = rowLabels[3]
            case "prod.csv":
                rowLabels = ["№", "Название", "Тип", "Цена", "Кол-во", "Ед. изм."]
                nameLabel = rowLabels[1]
                typeLabel = rowLabels[2]
                priceLabel = rowLabels[3]
                quantityLabel = rowLabels[4]
                unitLabel = rowLabels[5]

        reader = csv.reader(file, delimiter=';')

        for row in reader:
            match fileName:
                case "accs.csv":
                    login = row[1]
                    password = row[2]
                    role = roles.Role((int)(row[0])).name

                    if len(login) > len(loginLabel):
                        while len(loginLabel) < len(login):
                            loginLabel += " "
                    else:
                        while len(login) < len(loginLabel):
                            login += " "

                    if len(password) > len(passwordLabel):
                        while len(passwordLabel) < len(password):
                            passwordLabel += " "
                    else:
                        while len(password) < len(passwordLabel):
                            password += " "

                    if len(role) > len(roleLabel):
                        while len(roleLabel) < len(role):
                            roleLabel += " "
                    else:
                        while len(role) < len(roleLabel):
                            role += " "

                    csvList.append([login, password, role])
                case "prod.csv":
                    name = row[0]
                    type = row[1]
                    price = row[2]
                    quantity = row[3]
                    unit = row[4]

                    if len(name) > len(nameLabel):
                        while len(nameLabel) < len(name):
                            nameLabel += " "
                    else:
                        while len(name) < len(nameLabel):
                            name += " "

                    if len(type) > len(typeLabel):
                        while len(typeLabel) < len(type):
                            typeLabel += " "
                    else:
                        while len(type) < len(typeLabel):
                            type += " "

                    if len(price) > len(priceLabel):
                        while len(priceLabel) < len(price):
                            priceLabel += " "
                    else:
                        while len(price) < len(priceLabel):
                            price += " "

                    if len(quantity) > len(quantityLabel):
                        while len(quantityLabel) < len(quantity):
                            quantityLabel += " "
                    else:
                        while len(quantity) < len(quantityLabel):
                            quantity += " "

                    if len(unit) > len(unitLabel):
                        while len(unitLabel) < len(unit):
                            quantityLabel += " "
                    else:
                        while len(unit) < len(unitLabel):
                            unit += " "
                    
                    csvList.append([name, type, price, quantity, unit])

        match fileName:
            case "accs.csv":
                count = 0
                div = '+'

                for i in range(len(rowLabels[0])):
                    div += '-'
                div += '+'

                for i in range(len(loginLabel)):
                    div += '-'
                div += '+'

                for i in range(len(passwordLabel)):
                    div += '-'
                div += '+'

                for i in range(len(roleLabel)):
                    div += '-'
                div += '+'

                print(div)
                print('|' + rowLabels[0] + '|' + loginLabel + '|' + passwordLabel + '|' + roleLabel + '|')
                print(div)

                for item in csvList:
                    count += 1
                    print('|' + (str)(count) + '|' + item[0] + '|' + item[1] + '|' + item[2] + '|')
                    print(div)
            case "prod.csv":
                count = 0
                div = '+'

                for i in range(len(rowLabels[0])):
                    div += '-'
                div += '+'

                for i in range(len(nameLabel)):
                    div += '-'
                div += '+'

                for i in range(len(typeLabel)):
                    div += '-'
                div += '+'

                for i in range(len(priceLabel)):
                    div += '-'
                div += '+'

                for i in range(len(quantityLabel)):
                    div += '-'
                div += '+'

                for i in range(len(unitLabel)):
                    div += '-'
                div += '+'

                print(div)
                print('|' + rowLabels[0] + '|' + nameLabel + '|' + typeLabel + '|' + priceLabel + '|' + quantityLabel + '|' + unitLabel + '|')
                print(div)

                for item in csvList:
                    count += 1
                    print('|' + (str)(count) + '|' + item[0] + '|' + item[1] + '|' + item[2] + '|' + item[3] + '|' + item[4] + '|')
                    print(div)