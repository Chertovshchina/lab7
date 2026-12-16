import pytest
from calculations import calculate_average, find_max, count_positive


def test_calculate_average():
    assert calculate_average([10, 20, 30]) == 20
    assert calculate_average([5, 15, 25, 35]) == 20


def test_average_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])


def test_find_max():
    assert find_max([-10, -5, -20]) == -5
    assert find_max([3, 17, 9, 2]) == 17


def test_count_positive():
    assert count_positive([-1, 0, 1]) == 1
    assert count_positive([4, 8, -2, 0, 15]) == 3
