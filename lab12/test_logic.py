import copy

from logic import (
    add_record,
    delete_record,
    find_records,
    next_id,
    set_completed,
    statistics,
    validate_records,
)


def record(record_id, title="Игра", category="стратегии", amount=2, completed=False):
    return {
        "id": record_id,
        "title": title,
        "category": category,
        "amount": amount,
        "completed": completed,
    }


def expect_value_error(function, *arguments):
    try:
        function(*arguments)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена"


empty = []
assert validate_records(empty) == []
assert next_id(empty) == 1
assert statistics(empty) == {
    "total": 0,
    "completed": 0,
    "not_completed": 0,
    "amount_total": 0,
    "by_category": {},
}
assert find_records(empty, "py") == []

records = []
first = add_record(records, "  Python  ", "  стратегии ", 4)
second = add_record(records, "Шахматы", "стратегии", 2)
assert first == record(1, "Python", "стратегии", 4)
assert second["id"] == 2
assert set_completed(records, 2, True) is True
stats = statistics(records)
assert stats["total"] == 2
assert stats["completed"] == 1
assert stats["not_completed"] == 1
assert stats["amount_total"] == 6

assert [item["id"] for item in find_records(records, "PY")] == [1]
assert [item["id"] for item in find_records(records, "  шах ")] == [2]
assert find_records(records, "нет такой") == []
expect_value_error(find_records, records, "   ")

duplicate = add_record(records, "Python", "карточные", 3)
assert duplicate["id"] == 3
assert [item["id"] for item in find_records(records, "python")] == [1, 3]

before = copy.deepcopy(records)
statistics(records)
find_records(records, "py")
assert records == before

assert set_completed(records, 99, True) is False
assert delete_record(records, 99) is False
assert records == before

two_categories = [
    record(1, category="стратегии", amount=6, completed=True),
    record(2, category="карточные", amount=4),
    record(3, category="стратегии", amount=2),
]
assert statistics(two_categories) == {
    "total": 3,
    "completed": 1,
    "not_completed": 2,
    "amount_total": 12,
    "by_category": {"карточные": 4, "стратегии": 8},
}
assert list(statistics(two_categories)["by_category"]) == ["карточные", "стратегии"]

ids = [record(1), record(2)]
assert delete_record(ids, 1) is True
assert [item["id"] for item in ids] == [2]
assert add_record(ids, "Новая", "стратегии", 0)["id"] == 3

count_before = len(ids)
expect_value_error(add_record, ids, "  ", "стратегии", 2)
expect_value_error(add_record, ids, "Игра", "", 2)
expect_value_error(add_record, ids, "Игра", "стратегии", -1)
expect_value_error(add_record, ids, "Игра", "стратегии", True)
expect_value_error(add_record, ids, "Игра", "стратегии", "3")
assert len(ids) == count_before

assert validate_records([{**record(1), "extra": "сохраняется"}])
expect_value_error(validate_records, {"id": 1})
expect_value_error(validate_records, ["не объект"])
expect_value_error(validate_records, [record(1), record(1)])
expect_value_error(validate_records, [record(0)])
expect_value_error(validate_records, [record(True)])
expect_value_error(validate_records, [record(1, title=" ")])
expect_value_error(validate_records, [record(1, category=5)])
expect_value_error(validate_records, [record(1, amount=-1)])
expect_value_error(validate_records, [record(1, amount=True)])
expect_value_error(validate_records, [record(1, amount=2.5)])
expect_value_error(validate_records, [record(1, completed="false")])
expect_value_error(validate_records, [record(1, completed=0)])
missing = record(1)
del missing["category"]
expect_value_error(validate_records, [missing])

print("Проверки logic пройдены")
