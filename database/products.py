def create_prod_db():
    print("Создаем базу...")
    open('prod.csv', 'a').close()
    add_prod()