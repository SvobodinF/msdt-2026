from functions import average, normalize_text, select_numbers, sum_digits


def main():
    number = int(input("Целое число: "))
    text = input("Произвольный текст: ")
    numbers = [int(part) for part in input("Числа через пробел: ").split()]
    threshold = int(input("Порог: "))

    print(f"Сумма цифр: {sum_digits(number)}")

    average_value = average(numbers)
    if average_value is None:
        print("Нет данных")
    else:
        print(f"Среднее: {average_value}")

    print(f"Нормализованный текст: {normalize_text(text)}")
    print(f"Числа, не равные порогу: {select_numbers(numbers, threshold)}")


if __name__ == "__main__":
    main()
