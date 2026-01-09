my_storage = []


def add_transaction(cost: int | float, category: str):
    data = [cost, category]
    my_storage.append(data)


def get_transaction():
    return my_storage







