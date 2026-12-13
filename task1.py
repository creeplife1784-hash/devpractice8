numbers = []

try:
    with open("numbers.txt", "r", encoding="utf-8") as file:
        for line in file:
            try:
                numbers.append(int(line))
            except ValueError:
                print("Некорректное значение")
                exit()
except FileNotFoundError:
    print("Данного файла не существует")
    exit()

if not numbers:
    print("Данные отсутствуют")
    exit()
else:
    count = len(numbers)
    total = sum(numbers)
    minimum = min(numbers)
    maximum = max(numbers)
    average = total / count

with open("report.txt", "w", encoding="utf-8") as file:
    file.write(f"Количество: {count} \nСумма: {total} \nМинимум: {minimum} \nМаксимум: {maximum} \nСреднее: {average}")