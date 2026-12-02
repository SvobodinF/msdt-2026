from functions import average, normalize_text, select_numbers, sum_digits

assert sum_digits(0) == 0
assert sum_digits(507) == 12
assert sum_digits(-507) == 12
assert average([]) is None
assert average([2, 4, 6]) == 4
assert normalize_text("  ПРИВЕТ   Мир  ") == "привет мир"
assert normalize_text("   ") == ""
print("Базовые проверки пройдены")

assert select_numbers([-5, 0, 2, 5], 2) == [-5, 0, 5]
assert select_numbers([], 2) == []
assert select_numbers([1, 2, 3], 2) == [1, 3]
assert select_numbers([2, 5, 2, 5], 2) == [5, 5]

numbers = [-5, 0, 2, 5, 2]
original_numbers = numbers.copy()
select_numbers(numbers, 2)
assert numbers == original_numbers

print("Проверки варианта 7 пройдены")
