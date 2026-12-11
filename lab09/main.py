from table import column_sums, diagonal_pattern, row_sums, transform


def read_positive(prompt):
    value = int(input(prompt))
    while value <= 0:
        print("Нужно положительное число")
        value = int(input(prompt))
    return value


def read_matrix():
    rows = read_positive("Количество строк: ")
    columns = read_positive("Количество столбцов: ")
    matrix = []
    for _ in range(rows):
        row = [int(part) for part in input("Строка таблицы: ").split()]
        while len(row) != columns:
            print(f"Нужно ровно {columns} чисел")
            row = [int(part) for part in input("Повторите строку: ").split()]
        matrix.append(row)
    return matrix


def print_matrix(matrix):
    for row in matrix:
        print(*row)


def main():
    matrix = read_matrix()
    print(f"Суммы строк: {row_sums(matrix)}")
    print(f"Суммы столбцов: {column_sums(matrix)}")

    print("Исходная таблица:")
    print_matrix(matrix)
    print("Положительные увеличены на 5:")
    print_matrix(transform(matrix))

    size = read_positive("Размер узора: ")
    print("Диагональный узор:")
    print_matrix(diagonal_pattern(size))


if __name__ == "__main__":
    main()
