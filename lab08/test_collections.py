from collections_lab import (
    all_topics,
    common_topics,
    titles_in_category,
    totals_by_category,
    word_counts,
)

assert word_counts("Python, python! SQL") == {"python": 2, "sql": 1}
assert word_counts("!!!") == {}
assert word_counts("") == {}

first = ["python", "sql", "python"]
second = ["sql", "git"]
assert common_topics(first, second) == ["sql"]
assert all_topics(first, second) == ["git", "python", "sql"]
assert common_topics([], second) == []
assert all_topics([], second) == ["git", "sql"]

source_records = [
    {"title": "A", "category": "основное", "amount": 4},
    {"title": "B", "category": "дополнительное", "amount": 2},
    {"title": "C", "category": "основное", "amount": 3},
]
original_records = [record.copy() for record in source_records]
assert totals_by_category(source_records) == {"основное": 7, "дополнительное": 2}
assert titles_in_category(source_records, "основное") == ["A", "C"]
assert titles_in_category(source_records, "нет") == []
assert totals_by_category([]) == {}
assert source_records == original_records

print("Все проверки лабораторной работы 8 пройдены")
