def word_counts(text):
    counts = {}
    for word in text.lower().split():
        word = word.strip(".,!?;:")
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def print_word_counts(counts):
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")


def common_topics(first, second):
    return sorted(set(first) & set(second))


def all_topics(first, second):
    return sorted(set(first) | set(second))


def totals_by_category(records):
    totals = {}
    for record in records:
        category = record["category"]
        totals[category] = totals.get(category, 0) + record["amount"]
    return totals


def titles_in_category(records, category):
    result = []
    for record in records:
        if record["category"] == category:
            result.append(record["title"])
    return result


def category_total_key(item):
    category, total = item
    return -total, category


def sorted_category_totals(records):
    return sorted(totals_by_category(records).items(), key=category_total_key)


records = [
    {"title": "Монополия", "category": "стратегии", "amount": 6},
    {"title": "Шахматы", "category": "стратегии", "amount": 2},
    {"title": "Шашки", "category": "стратегии", "amount": 2},
    {"title": "Уно", "category": "карточные", "amount": 10},
    {"title": "Мафия", "category": "карточные", "amount": 10},
    {"title": "Дженга", "category": "на ловкость", "amount": 4},
]


def main():
    text = input("Текст для подсчёта слов: ")
    print_word_counts(word_counts(text))

    first = ["python", "sql", "python"]
    second = ["sql", "git"]
    print(f"Общие темы: {common_topics(first, second)}")
    print(f"Все темы: {all_topics(first, second)}")

    record = {"title": "Python", "hours": 4}
    record["hours"] = 6
    record["completed"] = False
    title, hours = (record["title"], record["hours"])
    print(f"Запись: {record}")
    print(f"Пара: {title}, {hours}")

    print("Сводка по категориям:")
    totals = totals_by_category(records)
    for category in sorted(totals):
        print(f"{category}: {totals[category]}")

    category = input("Категория для поиска: ")
    print(f"Названия: {titles_in_category(records, category)}")
    print(f"Категории по убыванию суммы: {sorted_category_totals(records)}")


if __name__ == "__main__":
    main()
