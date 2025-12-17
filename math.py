import pathlib
import importlib.util
import pytest

# Загружаем локальный модуль math.py под именем mymath (чтобы не конфликтовать со stdlib math)
module_path = pathlib.Path(__file__).resolve().parents[1] / "math.py"
spec = importlib.util.spec_from_file_location("mymath", str(module_path))
mymath = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mymath)


def test_add():
    assert mymath.add(2, 3) == 5


def test_divide_normal():
    assert mymath.divide(10, 2) == 5


def test_divide_zero():
    with pytest.raises(ValueError):
        mymath.divide(1, 0)


def test_factorial():
    assert mymath.factorial(5) == 120


def test_factorial_nonint():
    with pytest.raises(ValueError):
        mymath.factorial(3.5)


def test_cotangent():
    import math as _m
    val = mymath.cotangent(_m.radians(45))
    assert abs(val - 1.0) < 1e-9


def test_logarithm():
    assert pytest.approx(mymath.logarithm(100, 10)) == 2


def test_modulus():
    assert mymath.modulus(10, 3) == 1


def test_combination_and_permutation():
    assert mymath.combination(5, 2) == 10
    assert mymath.permutation(5, 2) == 20


def test_stats_functions():
    nums = [1, 2, 2, 3]
    assert mymath.mean(nums) == pytest.approx(2.0)
    assert mymath.median(nums) == 2
    assert mymath.mode(nums) == [2]
    assert mymath.variance(nums) == pytest.approx(0.5)
    assert mymath.standard_deviation(nums) == pytest.approx((0.5) ** 0.5)
