from budget.storage import add_transaction, get_transaction


def add_expense(cost: int | float, category: str):
    add_transaction(cost, category)


def get_total_expense():
    data: list = get_transaction()
    total = 0
    for item in data:
        total += item[0]
    return total


def get_transaction_by_category(category: str):
    results = []
    data = get_transaction()
    for item in data:
        if category.lower() == item[1].lower():
            results.append(item)
    return results


