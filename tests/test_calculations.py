import pytest
from calculations import (
    analyze_numbers,
    calculate_average,
    count_positive,
    find_max,
)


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


def test_analyze_positive_numbers():
    assert analyze_numbers([10, 20, 30]) == (10, 30, 20.0)


def test_analyze_negative_numbers():
    assert analyze_numbers([-10, -5, -20]) == (-20, -5, -35 / 3)


def test_analyze_mixed_numbers():
    assert analyze_numbers([-5, 0, 5, 10]) == (-5, 10, 2.5)


def test_analyze_single_element():
    assert analyze_numbers([7]) == (7, 7, 7.0)


def test_analyze_floats():
    min_val, max_val, avg_val = analyze_numbers([1.5, 2.5, 3.5])
    assert min_val == 1.5
    assert max_val == 3.5
    assert avg_val == pytest.approx(2.5)


def test_analyze_empty_list():
    with pytest.raises(ValueError):
        analyze_numbers([])
