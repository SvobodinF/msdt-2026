from files_lab import read_matrix, selected_sum, write_report
from table import column_sums, row_sums

PATH = "msdt-2026/lab10/"
MATRIX_PATH = PATH + "matrix.txt"
REPORT_PATH = PATH + "report.txt"


def read_positive_integer(prompt):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Ошибка: не целое число")
            continue
        if value <= 0:
            print("Ошибка: число должно быть больше нуля")
            continue
        return value


def join_numbers(numbers):
    return " ".join(str(number) for number in numbers)


def build_report(matrix):
    return [
        f"Суммы строк: {join_numbers(row_sums(matrix))}",
        f"Суммы столбцов: {join_numbers(column_sums(matrix))}",
        f"Результат варианта: {selected_sum(matrix)}",
    ]


def main():
    size = read_positive_integer("Положительное целое число: ")
    print(f"Получено: {size}")

    try:
        matrix = read_matrix(MATRIX_PATH)
    except FileNotFoundError:
        print(f"Файл не найден: {MATRIX_PATH}")
        return
    except UnicodeError:
        print(f"Файл {MATRIX_PATH} не в кодировке UTF-8")
        return
    except ValueError as error:
        print(f"Неверный формат {MATRIX_PATH}: {error}")
        return
    except OSError as error:
        print(f"Нет доступа к {MATRIX_PATH}: {error.strerror}")
        return

    lines = build_report(matrix)
    try:
        write_report(REPORT_PATH, lines)
    except OSError as error:
        print(f"Не удалось записать {REPORT_PATH}: {error.strerror}")
        return

    for line in lines:
        print(line)
    print(f"Отчёт сохранён в {REPORT_PATH}")


if __name__ == "__main__":
    main()
