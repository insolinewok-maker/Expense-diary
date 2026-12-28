import json

FILENAME = "expenses.json"


def load_expenses():
    """
    Загружает список расходов из expenses.json (или пустой список, если файла нет).
    """
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_expenses(expenses):
    """
    Перезаписывает файл в актуальную версию.
    """
    with open(FILENAME, "w", encoding="utf-8") as file:
        json.dump(expenses, file, ensure_ascii=False, indent=4)


def add_expense(expenses):
    """
    Добавляет новый расход с суммой, описанием и категорией.
    """
    try:
        amount = float(input("Введите сумму расхода: "))
        if amount <= 0:
            print("Вы ввели отрицательное число!!!")
            return
    except ValueError:
        print("Ошибка: сумма должна быть числом!")
        return

    description = input("Введите описание расхода: ")
    if description.strip() == "":
        print("Вы ввели некорректное описание расхода!!!")
        return
    
    print("Выберите категорию:\n1. Продукты\n2. Транспорт\n3. Развлечения\n4. Другое")
    cat_choice = input("Введите номер категории: ")
    
    if cat_choice == "1":
        category = "Продукты"
    elif cat_choice == "2":
        category = "Транспорт"
    elif cat_choice == "3":
        category = "Развлечения"
    elif cat_choice == "4":
        category = "Другое"
    else:
        print("Вы сделали неправильный выбор категории!!!")
        return

    if not expenses:
        new_id = 1
    else:
        new_id = max(exp["id"] for exp in expenses) + 1

    expenses.append({
        "id": new_id,
        "amount": amount,
        "description": description,
        "category": category
    })
    save_expenses(expenses)
    print("Расход добавлен!")


def show_expenses(expenses):
    """
    Показывает все записанные расходы.
    """
    if not expenses:
        print("Список расходов пуст!")
        return

    print("<=== Список расходов ===>")
    for exp in expenses:
        print(f"ID: {exp['id']} | Сумма: {exp['amount']} | Категория: {exp['category']} | Описание: {exp['description']}")


def calculate_by_categories(expenses):
    """
    Считает общую сумму расходов по каждой категории.
    """
    if not expenses:
        print("Данных для анализа нет!")
        return

    totals = {}
    for exp in expenses:
        cat = exp["category"]
        totals[cat] = totals.get(cat, 0) + exp["amount"]

    print("<=== Расходы по категориям ===>")
    for cat, total in totals.items():
        print(f"{cat}: {total}")


def main():
    """
    Основное меню.
    """
    expenses = load_expenses()

    while True:
        print("\n<=== Дневник расходов ===>")
        print("1. Добавить расход")
        print("2. Показать все расходы")
        print("3. Посчитать по категориям")
        print("4. Выход")
        
        choice = input("Выберите действие: ")
        
        if choice == "4":
            save_expenses(expenses)
            print("До свидания!")
            break
        elif choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            calculate_by_categories(expenses)
        else:
            print("Неверный выбор!")


if __name__ == "__main__":
    main()
