def save_products(products):
    with open("products.txt", "w", encoding="utf-8") as file:
        for name, quantity in products.items():
            file.write(f"{name}: {quantity}\n")

products = {}
try:
    with open("products.txt", "r", encoding="utf-8") as file:
        for line in file:
            result = line.split(":")
            if len(result) != 2:
                print("Некорректная строка была удалена")
                continue
            name = result[0].strip()
            try:
                quantity = int(result[1].strip())
            except ValueError:
                print("Некорректное значение было удалено")
                continue
            if quantity <= 0:
                print("Некорректное значение было удалено")
                continue
            products[name] = quantity
except FileNotFoundError:
    print("Данного файла не существует")
    exit()

while True:
    print("1. Добавить товар")
    print("2. Показать товары")
    print("3. Редактирование кол-во товара")
    print("4. Удалить товар")
    print("0. Выход")

    choice = input("Выберите действие: ")
    if choice not in ("0", "1", "2", "3", "4"):
        print("Такого пункта меню нет")
        continue

    if choice == "0":
        print("Работа программы завершена, гуляй Вась 🤙")
        break

    if choice == "1":
        name = input("Введите название товара: ")
        if name in products:
            print(f"Товар '{name}' - уже существует")
            continue
        try:
            quantity = int(input("Введите количество товара: "))
        except ValueError:
            print("Введите корректное значение\n")
            continue
        if quantity <= 0:
            print("Количество должно быть больше 0")
            continue
        products[name] = quantity
        save_products(products)
        print(f"Товар '{name}' - добавлен")

    if choice == "2":
        print("-------------------")
        for name, quantity in products.items():
            print(f"{name}: {quantity}")
        print("-------------------")

    if choice == "3":
        name = input("Введите название товара: ")
        if name not in products:
            print(f"Товар '{name}' - не найден")
            continue
        try:
            quantity = int(input("Введите новое количество товара: "))
        except ValueError:
            print("Введите корректное значение")
            continue
        if quantity <= 0:
            print("Количество должно быть больше 0")
            continue
        products[name] = quantity
        save_products(products)
        print(f"Количество товара '{name}' - изменено на {quantity}")

    if choice == "4":
        name = input("Введите название товара: ")
        if name not in products:
            print(f"Товар '{name}' - не найден")
            continue
        del products[name]
        save_products(products)
        print(f"Товар успешно удалён")