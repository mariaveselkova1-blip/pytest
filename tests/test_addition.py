import pytest


def add_numbers(*args):
    return sum(args)


# Параметризованная фикстура
@pytest.fixture(
    params=[
        ((2, 3), 5),          # два положительных
        ((10, -3, -2), 5),    # разные знаки
        ((0, 5, -5, 2), 2),   # с нулями
    ]
)
def numbers(request):
    return request.param


# Тест через фикстуру
def test_add_numbers(numbers):
    values, expected = numbers
    assert add_numbers(*values) == expected
