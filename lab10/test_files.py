from pathlib import Path
from tempfile import TemporaryDirectory

from files_lab import read_matrix, selected_sum


def write(directory, text):
    path = Path(directory) / "matrix.txt"
    path.write_text(text, encoding="utf-8")
    return path


def expect_value_error(directory, text, fragment=""):
    path = write(directory, text)
    try:
        read_matrix(path)
    except ValueError as error:
        assert fragment in str(error), str(error)
    else:
        assert False, "Ошибка не обнаружена"


with TemporaryDirectory() as directory:
    assert read_matrix(write(directory, "1 2\n7 -1\n")) == [[7, -1]]
    assert read_matrix(write(directory, "1 1\n0\n")) == [[0]]
    assert read_matrix(write(directory, "1 1\n5")) == [[5]]
    assert read_matrix(write(directory, "2 3\n1 -2 3\n4 0 -6\n")) == [[1, -2, 3], [4, 0, -6]]

    expect_value_error(directory, "")
    expect_value_error(directory, "0 3\n")
    expect_value_error(directory, "1\n5\n", "Строка 1")
    expect_value_error(directory, "a b\n", "Строка 1")
    expect_value_error(directory, "1 2\n1\n", "Строка 2")
    expect_value_error(directory, "1 2\n1 x\n", "Строка 2")
    expect_value_error(directory, "1 1\n1\n2\n")
    expect_value_error(directory, "2 1\n1\n")
    expect_value_error(directory, "1 1\n1\n\n")
    expect_value_error(directory, "2 1\n\n1\n", "Строка 2")

    try:
        read_matrix(Path(directory) / "missing.txt")
    except FileNotFoundError:
        pass
    else:
        assert False, "Ошибка не обнаружена"

    bad_encoding = Path(directory) / "cp1251.txt"
    bad_encoding.write_bytes("1 1\nпять\n".encode("cp1251"))
    try:
        read_matrix(bad_encoding)
    except UnicodeError:
        pass
    else:
        assert False, "Ошибка не обнаружена"

matrix = [[1, -2, 3], [4, 0, -6]]
assert selected_sum(matrix) == 2
assert matrix == [[1, -2, 3], [4, 0, -6]]
assert selected_sum([[7]]) == 0
assert selected_sum([[-2]]) == -2
assert selected_sum([[3]]) == 3
assert selected_sum([[-3, 4]]) == 0
assert selected_sum([]) == 0

print("Все проверки лабораторной работы 10 пройдены")
