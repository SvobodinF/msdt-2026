import json
import os

from logic import validate_records


def load_records(path):
    """Читает и проверяет JSON. Файл не изменяет.

    FileNotFoundError — файла нет, UnicodeError — не UTF-8,
    json.JSONDecodeError — повреждённый JSON, ValueError — неверная структура.
    """
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)
    return validate_records(data)


def save_records(path, records):
    """Записывает список в JSON (UTF-8). При ошибке выбрасывает OSError.

    Сначала пишет во временный файл, затем заменяет основной,
    поэтому при сбое записи прежний файл остаётся целым.
    """
    temporary = f"{path}.tmp"
    try:
        with open(temporary, "w", encoding="utf-8") as file:
            json.dump(records, file, ensure_ascii=False, indent=2)
            file.write("\n")
        os.replace(temporary, path)
    except OSError:
        if os.path.exists(temporary):
            os.remove(temporary)
        raise
