from budget.manager import add_expense, get_total_expense, get_transaction_by_category


def run_app():
    while True:
        print(
            "1 - Добавить расход, 2 - Показать общую сумму, 3 - Найти расходы по категории, 4 - Выход"
        )
        operation = input(">> ")

        if operation == "1":

            try:
                amount = int(input("Введите сумму операции: "))
            except ValueError:
                print("Ошибка: Сумма операции должна быть числом!")
                continue

            category = input("Введите категорию операции: ")
            add_expense(amount, category)
            print("Добавлено")

        elif operation == "2":
            total = get_total_expense()
            print(total)

        elif operation == "3":
            choice_category = input("Введите категорию: ")
            results = get_transaction_by_category(choice_category)

            if not results:
                print(f"По категории '{choice_category}' ничего не найдено.")

            else:
                print(f"Расходы: {choice_category}")

                for item in results:
                    print(f"- {item[0]} руб.")

        elif operation == "4":
            break

        else:
            print("Вы можете ввести только 1, 2, 3 или 4. Попробуйте еще раз")


if __name__ == "__main__":
    run_app()
