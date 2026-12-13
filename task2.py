visitors = []

def visit():
    try:
        with open("visitors.txt", "r", encoding="utf-8") as file:
            for line in file:
                try:
                    visitors.append(int(line))
                except ValueError:
                    print("Некорректное значение")
                    exit()
            return visitors
    except FileNotFoundError:
        print("Файл не найден")
        exit()

result = visit()
count = len(result)
print(f"Всего посещений: {count}")
unique_visitors = set(result)
count_unique_visitors = len(unique_visitors)
print(f"Уникальных посетителей: {count_unique_visitors}")
repeat_visits = count - count_unique_visitors
print(f"Повторных посещений: {repeat_visits}")

with open("unique_visitors.txt", "w", encoding="utf-8") as file:
    for unique_visitor in unique_visitors:
        file.write(f"{unique_visitor}\n")