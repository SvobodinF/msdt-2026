import json


def is_positive_int(value):
    return type(value) is int and value > 0


def validate_todos(data):
    if type(data) is not list:
        raise ValueError("Корень JSON должен быть списком")
    seen_ids = set()
    for index, todo in enumerate(data):
        position = f"Запись {index}"
        if type(todo) is not dict:
            raise ValueError(f"{position}: ожидался объект")
        for key in ("id", "userId"):
            if key not in todo:
                raise ValueError(f"{position}: нет поля {key}")
            if not is_positive_int(todo[key]):
                raise ValueError(f"{position}: {key} должен быть положительным целым")
        title = todo.get("title")
        if type(title) is not str or not title.strip():
            raise ValueError(f"{position}: title должен быть непустой строкой")
        if type(todo.get("completed")) is not bool:
            raise ValueError(f"{position}: completed должен быть true или false")
        if todo["id"] in seen_ids:
            raise ValueError(f"{position}: повторный id {todo['id']}")
        seen_ids.add(todo["id"])
    return data


def completion_counts(todos):
    counts = {}
    for todo in todos:
        user_id = todo["userId"]
        counts[user_id] = counts.get(user_id, 0) + int(todo["completed"])
    return counts


def top_users(counts):
    if not counts:
        return []
    best = max(counts.values())
    if best == 0:
        return []
    return sorted(user_id for user_id, count in counts.items() if count == best)


def leader_tasks(todos, leaders):
    return [todo for todo in todos if todo["completed"] and todo["userId"] in leaders]


def select_tasks(todos, user_id, parameter=None):
    return [todo for todo in todos if todo["userId"] == user_id and todo["id"] % 2 == 1]


def load_json(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
