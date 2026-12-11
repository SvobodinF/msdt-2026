import json
from pathlib import Path

from analysis import (
    completion_counts,
    leader_tasks,
    load_json,
    save_json,
    select_tasks,
    top_users,
    validate_todos,
)

FOLDER = Path(__file__).resolve().parent
TODOS_PATH = FOLDER / "todos.json"
LEADERS_PATH = FOLDER / "leaders.json"
SELECTED_PATH = FOLDER / "selected.json"


def read_positive_integer(prompt):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Ошибка: не целое число")
            continue
        if value <= 0:
            print("Ошибка: число должно быть больше нуля")
            continue
        return value


def read_todos():
    try:
        return validate_todos(load_json(TODOS_PATH))
    except FileNotFoundError:
        print(f"Файл не найден: {TODOS_PATH.name}")
    except UnicodeError:
        print(f"Файл {TODOS_PATH.name} не в кодировке UTF-8")
    except json.JSONDecodeError as error:
        print(f"Некорректный JSON в {TODOS_PATH.name}: строка {error.lineno}, {error.msg}")
    except ValueError as error:
        print(f"Неверная структура {TODOS_PATH.name}: {error}")
    except OSError as error:
        print(f"Нет доступа к {TODOS_PATH.name}: {error.strerror}")
    return None


def task_ids(todos):
    return [todo["id"] for todo in todos]


def main():
    todos = read_todos()
    if todos is None:
        return

    counts = completion_counts(todos)
    leaders = top_users(counts)
    leaders_result = leader_tasks(todos, leaders)

    user_id = read_positive_integer("user_id: ")
    selected = select_tasks(todos, user_id)

    print("Выполнено задач по пользователям:")
    for user in sorted(counts):
        print(f"  {user}: {counts[user]}")
    print(f"Лидеры: {', '.join(str(user) for user in leaders) or 'нет'}")
    print(f"Задачи лидеров: {task_ids(leaders_result)}")
    print(f"Нечётные id пользователя {user_id}: {task_ids(selected)}")

    try:
        save_json(LEADERS_PATH, leaders_result)
        save_json(SELECTED_PATH, selected)
    except OSError as error:
        print(f"Не удалось сохранить результаты: {error.strerror}")
        return
    print(f"Сохранено: {LEADERS_PATH.name}, {SELECTED_PATH.name}")


if __name__ == "__main__":
    main()
