import copy
from pathlib import Path
from tempfile import TemporaryDirectory

from analysis import (
    completion_counts,
    leader_tasks,
    load_json,
    save_json,
    select_tasks,
    top_users,
    validate_todos,
)


def task(task_id, user_id, completed, title="Задача"):
    return {"id": task_id, "userId": user_id, "title": title, "completed": completed}


def ids(todos):
    return [todo["id"] for todo in todos]


def expect_value_error(data):
    try:
        validate_todos(data)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена"


todos = load_json(Path(__file__).resolve().parent / "todos.json")
original = copy.deepcopy(todos)
assert validate_todos(todos) == todos

counts = completion_counts(todos)
assert counts == {5: 2, 10: 2}
leaders = top_users(counts)
assert leaders == [5, 10]
assert ids(leader_tasks(todos, leaders)) == [1, 3, 4, 5]

assert completion_counts([]) == {}
assert top_users({}) == []
not_done = [task(1, 5, False), task(2, 7, False)]
assert completion_counts(not_done) == {5: 0, 7: 0}
assert top_users(completion_counts(not_done)) == []
assert leader_tasks(not_done, top_users(completion_counts(not_done))) == []

single = [task(1, 5, True), task(2, 5, True), task(3, 7, True), task(4, 8, False)]
assert completion_counts(single) == {5: 2, 7: 1, 8: 0}
assert top_users(completion_counts(single)) == [5]
assert top_users({3: 1, 1: 1, 2: 0}) == [1, 3]

assert ids(select_tasks(todos, 5)) == [1, 5]
assert ids(select_tasks(todos, 10)) == [3]
assert select_tasks(todos, 99) == []
assert select_tasks([task(2, 5, True), task(4, 5, False)], 5) == []
assert select_tasks([], 5) == []
assert todos == original

expect_value_error({"id": 1})
expect_value_error([task(1, 5, True), task(1, 6, False)])
expect_value_error([{"id": 1, "title": "Ввод", "completed": True}])
expect_value_error([task(1, 5, "false")])
expect_value_error([task(True, 5, True)])
expect_value_error([task(0, 5, True)])
expect_value_error([task(1, 5, True, "   ")])
expect_value_error(["не объект"])
assert validate_todos([{**task(1, 5, True), "extra": None}])

with TemporaryDirectory() as directory:
    path = Path(directory) / "selected.json"
    selected = select_tasks(todos, 5)
    save_json(path, selected)
    assert load_json(path) == selected

print("Все проверки лабораторной работы 11 пройдены")
