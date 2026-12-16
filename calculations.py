def calculate_average(numbers: list[float]) -> float:
    """Возвращает среднее арифметическое элементов списка."""
    if not numbers:
        raise ValueError("Список чисел не может быть пустым")
    return sum(numbers) / len(numbers)


def find_max(numbers: list[float]) -> float:
    """Возвращает максимальное значение из списка чисел."""
    if not numbers:
        raise ValueError("Список чисел не может быть пустым")
    return max(numbers)


def count_positive(numbers: list[float]) -> int:
    """Подсчитывает количество строго положительных чисел в списке."""
    return sum(1 for number in numbers if number > 0)
