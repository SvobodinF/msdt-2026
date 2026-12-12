FIELDS = ("id", "title", "category", "amount", "completed")


def is_text(value):
    return type(value) is str and value.strip() != ""


def validate_amount(amount):
    """Проверяет количество участников: целое, не меньше нуля, не bool."""
    if type(amount) is not int or amount < 0:
        raise ValueError("Количество участников должно быть целым числом не меньше 0")
    return amount


def validate_records(records):
    """Проверяет весь набор. При первой ошибке выбрасывает ValueError, список не меняет."""
    if type(records) is not list:
        raise ValueError("Корень JSON должен быть списком")
    seen_ids = set()
    for index, record in enumerate(records):
        position = f"Запись {index + 1}"
        if type(record) is not dict:
            raise ValueError(f"{position}: ожидался объект")
        for field in FIELDS:
            if field not in record:
                raise ValueError(f"{position}: нет поля {field}")
        record_id = record["id"]
        if type(record_id) is not int or record_id <= 0:
            raise ValueError(f"{position}: id должен быть положительным целым")
        if record_id in seen_ids:
            raise ValueError(f"{position}: повторный id {record_id}")
        seen_ids.add(record_id)
        if not is_text(record["title"]):
            raise ValueError(f"{position}: title должен быть непустой строкой")
        if not is_text(record["category"]):
            raise ValueError(f"{position}: category должна быть непустой строкой")
        if type(record["amount"]) is not int or record["amount"] < 0:
            raise ValueError(f"{position}: amount должен быть целым числом не меньше 0")
        if type(record["completed"]) is not bool:
            raise ValueError(f"{position}: completed должен быть true или false")
    return records


def next_id(records):
    """Возвращает max(id) + 1 или 1 для пустого списка."""
    if not records:
        return 1
    return max(record["id"] for record in records) + 1


def add_record(records, title, category, amount):
    """Добавляет запись в конец списка (изменяет список) и возвращает её.

    Пробелы по краям названия и категории убираются, статус — False.
    При некорректных данных выбрасывает ValueError, список не меняется.
    """
    if not is_text(title):
        raise ValueError("Название не должно быть пустым")
    if not is_text(category):
        raise ValueError("Категория не должна быть пустой")
    validate_amount(amount)
    record = {
        "id": next_id(records),
        "title": title.strip(),
        "category": category.strip(),
        "amount": amount,
        "completed": False,
    }
    records.append(record)
    return record


def sorted_records(records):
    """Возвращает новый список, отсортированный по id. Исходный не меняет."""
    return sorted(records, key=lambda record: record["id"])


def find_records(records, query):
    """Возвращает новый список записей, в названии которых есть query без учёта регистра.

    Пустой запрос (после strip) — ValueError. Исходный список не меняет.
    """
    if not is_text(query):
        raise ValueError("Поисковый запрос не должен быть пустым")
    needle = query.strip().casefold()
    return [record for record in sorted_records(records) if needle in record["title"].casefold()]


def find_by_id(records, record_id):
    """Возвращает запись с данным id или None."""
    for record in records:
        if record["id"] == record_id:
            return record
    return None


def set_completed(records, record_id, completed):
    """Устанавливает статус записи (изменяет запись). True — успех, False — id не найден."""
    record = find_by_id(records, record_id)
    if record is None:
        return False
    record["completed"] = completed
    return True


def delete_record(records, record_id):
    """Удаляет запись из списка (изменяет список). True — успех, False — id не найден.

    Идентификаторы остальных записей не меняются.
    """
    record = find_by_id(records, record_id)
    if record is None:
        return False
    records.remove(record)
    return True


def statistics(records):
    """Возвращает словарь статистики. Исходный список не меняет.

    Ключи: total, completed, not_completed, amount_total,
    by_category — словарь {категория: сумма amount} с ключами по алфавиту.
    """
    completed = sum(1 for record in records if record["completed"])
    totals = {}
    for record in records:
        category = record["category"].strip()
        totals[category] = totals.get(category, 0) + record["amount"]
    return {
        "total": len(records),
        "completed": completed,
        "not_completed": len(records) - completed,
        "amount_total": sum(record["amount"] for record in records),
        "by_category": {category: totals[category] for category in sorted(totals)},
    }
