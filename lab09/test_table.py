from table import column_sums, diagonal_pattern, row_sums, transform

matrix = [[1, 2, 3], [4, 5, 6]]
assert row_sums(matrix) == [6, 15]
assert column_sums(matrix) == [5, 7, 9]
assert matrix == [[1, 2, 3], [4, 5, 6]]

assert row_sums([[7]]) == [7]
assert column_sums([[7]]) == [7]
assert diagonal_pattern(1) == [[0]]

column = [[1], [-1], [0]]
assert row_sums(column) == [1, -1, 0]
assert column_sums(column) == [0]

assert row_sums([]) == []
assert column_sums([]) == []
assert transform([]) == []

assert diagonal_pattern(3) == [[0, 1, 1], [2, 0, 1], [2, 2, 0]]

source = [[-2, 0, 3], [4, -5, 6]]
result = transform(source)
assert result == [[-2, 0, 8], [9, -5, 11]]
result[0][0] = 100
assert source == [[-2, 0, 3], [4, -5, 6]]

pattern = diagonal_pattern(2)
pattern[0][0] = 9
assert pattern == [[9, 1], [2, 0]]

print("Все проверки лабораторной работы 9 пройдены")
