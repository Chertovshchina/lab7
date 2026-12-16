from calculations import calculate_average, find_max, count_positive


def main():
    print("Среднее значение:", calculate_average([10, 20, 30]))
    print("Максимальное значение:", find_max([-10, -5, -20]))
    print("Количество положительных:", count_positive([-1, 0, 1]))


if __name__ == "__main__":
    main()
