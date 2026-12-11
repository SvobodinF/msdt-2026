def row_sums(matrix):
    return [sum(row) for row in matrix]


def column_sums(matrix):
    if not matrix:
        return []
    columns = len(matrix[0])
    sums = [0] * columns
    for row in matrix:
        for column in range(columns):
            sums[column] += row[column]
    return sums


def diagonal_pattern(size):
    pattern = []
    for row in range(size):
        line = []
        for column in range(size):
            if row == column:
                line.append(0)
            elif row < column:
                line.append(1)
            else:
                line.append(2)
        pattern.append(line)
    return pattern


def transform(matrix):
    result = []
    for row in matrix:
        new_row = []
        for value in row:
            if value > 0:
                new_row.append(value + 5)
            else:
                new_row.append(value)
        result.append(new_row)
    return result
