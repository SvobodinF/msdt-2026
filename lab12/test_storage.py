import json
from pathlib import Path
from tempfile import TemporaryDirectory

from storage import load_records, save_records

records = [
    {"id": 2, "title": "Уно", "category": "карточные", "amount": 4, "completed": True},
    {"id": 5, "title": "Мафия", "category": "ролевые", "amount": 10, "completed": False},
]


def expect_error(error_type, path):
    try:
        load_records(path)
    except error_type:
        pass
    else:
        assert False, "Ошибка не обнаружена"


with TemporaryDirectory() as directory:
    path = Path(directory) / "data.json"

    save_records(path, records)
    assert load_records(path) == records
    assert "Уно" in path.read_text(encoding="utf-8")
    assert not Path(f"{path}.tmp").exists()

    save_records(path, [])
    assert load_records(path) == []

    expect_error(FileNotFoundError, Path(directory) / "missing.json")

    broken = "[{'id': 1}]"
    path.write_text(broken, encoding="utf-8")
    expect_error(json.JSONDecodeError, path)
    assert path.read_text(encoding="utf-8") == broken

    duplicate = json.dumps([records[0], records[0]], ensure_ascii=False)
    path.write_text(duplicate, encoding="utf-8")
    expect_error(ValueError, path)
    assert path.read_text(encoding="utf-8") == duplicate

    path.write_bytes(json.dumps(records, ensure_ascii=False).encode("cp1251"))
    expect_error(UnicodeError, path)

    save_records(path, records)
    folder_as_target = Path(directory) / "folder"
    folder_as_target.mkdir()
    try:
        save_records(folder_as_target, records)
    except OSError:
        pass
    else:
        assert False, "Ошибка не обнаружена"
    assert load_records(path) == records

print("Проверки storage пройдены")
