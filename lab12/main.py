import json
from pathlib import Path

from logic import (
    add_record,
    delete_record,
    find_by_id,
    find_records,
    set_completed,
    sorted_records,
    statistics,
)
from storage import load_records, save_records

DATA_PATH = Path(__file__).resolve().parent / "data.json"

MENU = """
1. Показать игры
2. Добавить игру
3. Найти игры
4. Изменить статус
5. Удалить игру
6. Статистика
7. Сохранить
8. Выйти"""


def participants(amount):
    if amount % 10 == 1 and amount % 100 != 11:
        word = "участник"
    elif 2 <= amount % 10 <= 4 and not 12 <= amount % 100 <= 14:
        word = "участника"
    else:
        word = "участников"
    return f"{amount} {word}"


def status_text(completed):
    return "проведена" if completed else "не проведена"


def format_record(record):
    return (
        f"{record['id']}. {record['title']} | {record['category']} | "
        f"{participants(record['amount'])} | {status_text(record['completed'])}"
    )


def print_records(records):
    if not records:
        print("Нет записей")
        return
    for record in sorted_records(records):
        print(format_record(record))


def read_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Ошибка: значение не должно быть пустым")


def read_integer(prompt, minimum):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Ошибка: нужно целое число")
            continue
        if value < minimum:
            print(f"Ошибка: число должно быть не меньше {minimum}")
            continue
        return value


def load_or_stop():
    try:
        records = load_records(DATA_PATH)
    except FileNotFoundError:
        print(f"Файл {DATA_PATH.name} не найден, начинаем с пустого списка")
        return []
    except UnicodeError:
        print(f"Файл {DATA_PATH.name} не в кодировке UTF-8")
    except json.JSONDecodeError as error:
        print(f"Повреждённый JSON в {DATA_PATH.name}: строка {error.lineno}, {error.msg}")
    except ValueError as error:
        print(f"Неверная структура {DATA_PATH.name}: {error}")
    except OSError as error:
        print(f"Нет доступа к {DATA_PATH.name}: {error.strerror}")
    else:
        print(f"Загружено записей: {len(records)}")
        return records
    print("Запуск прекращён, файл не изменён")
    return None


def save(records):
    try:
        save_records(DATA_PATH, records)
    except OSError as error:
        print(f"Ошибка сохранения: {error.strerror}")
        return False
    print(f"Сохранено записей: {len(records)}")
    return True


def add_command(records):
    title = read_text("Название игры: ")
    category = read_text("Категория: ")
    amount = read_integer("Количество участников: ", 0)
    record = add_record(records, title, category, amount)
    print(f"Добавлена игра с ID {record['id']}")


def find_command(records):
    query = input("Часть названия: ")
    try:
        found = find_records(records, query)
    except ValueError as error:
        print(f"Ошибка: {error}")
        return
    if not found:
        print("Ничего не найдено")
        return
    print_records(found)


def status_command(records):
    record_id = read_integer("ID игры: ", 1)
    if find_by_id(records, record_id) is None:
        print(f"Игра с ID {record_id} не найдена")
        return
    while True:
        answer = input("1 — проведена, 2 — не проведена: ").strip()
        if answer in ("1", "2"):
            break
        print("Ошибка: введите 1 или 2")
    completed = answer == "1"
    set_completed(records, record_id, completed)
    print(f"Статус игры {record_id}: {status_text(completed)}")


def delete_command(records):
    record_id = read_integer("ID игры: ", 1)
    record = find_by_id(records, record_id)
    if record is None:
        print(f"Игра с ID {record_id} не найдена")
        return
    answer = input(f"Удалить «{record['title']}»? (да/нет): ").strip().lower()
    if answer != "да":
        print("Удаление отменено")
        return
    delete_record(records, record_id)
    print(f"Игра {record_id} удалена")


def statistics_command(records):
    stats = statistics(records)
    print(f"Всего игр: {stats['total']}")
    print(f"Проведено: {stats['completed']}")
    print(f"Не проведено: {stats['not_completed']}")
    print(f"Всего участников: {stats['amount_total']}")
    print("Участники по категориям:")
    if not stats["by_category"]:
        print("  нет категорий")
    for category, total in stats["by_category"].items():
        print(f"  {category}: {total}")


def exit_command(records):
    while True:
        answer = input("Сохранить данные перед выходом? (да/нет): ").strip().lower()
        if answer == "да":
            return save(records)
        if answer == "нет":
            return True
        print("Ответьте «да» или «нет»")


COMMANDS = {
    "1": print_records,
    "2": add_command,
    "3": find_command,
    "4": status_command,
    "5": delete_command,
    "6": statistics_command,
    "7": save,
}


def main():
    records = load_or_stop()
    if records is None:
        return
    while True:
        print(MENU)
        choice = input("Команда: ").strip()
        if choice == "8":
            if exit_command(records):
                print("До свидания")
                return
        elif choice in COMMANDS:
            COMMANDS[choice](records)
        else:
            print("Неизвестная команда")


if __name__ == "__main__":
    main()
