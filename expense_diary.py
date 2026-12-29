import json

FILENAME = "expenses.json"


def make_validator(min_val, max_val):
    """
    Добаление валидатора, для гибкого лимита.
    """
    def validator(value):
        return min_val < value <= max_val
    return validator


is_valid_amount = make_validator(0, 1_000_000)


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


def make_session_counter():
    """
    Счётчик создания расходов за одну сессию.
    """
    count_session = 0
    def increment():
        nonlocal count_session
        count_session += 1
        return count_session
    def get_count():
        return count_session
    return increment, get_count


def add_expense(expenses, increment):
    """
    Добавляет новый расход с суммой, описанием и категорией.
    """
    try:
        amount = float(input("Введите сумму расхода: "))

        if not is_valid_amount(amount):
            print("Сумма должна быть больше 0 и не больше 1 000 000!")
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
    
    categories = {"1": "Продукты", "2": "Транспорт", "3": "Развлечения", "4": "Другое"}

    if cat_choice not in categories:
        print("Вы выбрали не существующую категорию!!!")
        return
    
    category = categories[cat_choice]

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
    increment()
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


def recursive_total(expenses):
    """
    Сложение всех расходов, с помощью рекурсии.
    """
    if not expenses:
        return 0
    return expenses[0]["amount"] + recursive_total(expenses[1:])


def main():
    """
    Основное меню.
    """
    expenses = load_expenses()
    increment, get_count = make_session_counter()

    while True:
        print("\n<=== Дневник расходов ===>")
        print("1. Добавить расход")
        print("2. Показать все расходы")
        print("3. Посчитать по категориям")
        print("4. Общая сумма")
        print("5. Выход")
        
        choice = input("Выберите действие: ")
        
        if choice == "5":
            save_expenses(expenses)
            print(f"Добавлено за сессию: {get_count()}")
            print("До свидания!")
            break
        elif choice == "1":
            add_expense(expenses, increment)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            calculate_by_categories(expenses)
        elif choice == "4":
            total = recursive_total(expenses)
            print(f"Общая сумма всех расходов:", total)
        else:
            print("Неверный выбор!")


if __name__ == "__main__":
    main()