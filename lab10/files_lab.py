def parse_numbers(line, line_number):
    try:
        return [int(part) for part in line.split()]
    except ValueError:
        raise ValueError(f"Строка {line_number}: ожидались целые числа") from None


def read_matrix(path):
    with open(path, "r", encoding="utf-8") as file:
        content = file.read()

    if content == "":
        raise ValueError("Файл пустой")
    if content.endswith("\n"):
        content = content[:-1]
    lines = content.split("\n")

    header = parse_numbers(lines[0], 1)
    if len(header) != 2:
        raise ValueError("Строка 1: ожидалось два числа — строки и столбцы")
    rows, columns = header
    if rows <= 0 or columns <= 0:
        raise ValueError("Строка 1: размеры должны быть больше нуля")

    data_lines = lines[1:]
    if len(data_lines) != rows:
        raise ValueError(f"Ожидалось строк данных: {rows}, получено: {len(data_lines)}")

    matrix = []
    for index, line in enumerate(data_lines):
        line_number = index + 2
        row = parse_numbers(line, line_number)
        if len(row) != columns:
            raise ValueError(f"Строка {line_number}: ожидалось {columns} чисел, получено {len(row)}")
        matrix.append(row)
    return matrix


def selected_sum(matrix):
    total = 0
    for row in matrix:
        for value in row:
            if -2 <= value <= 3:
                total += value
    return total


def write_report(path, lines):
    with open(path, "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")
