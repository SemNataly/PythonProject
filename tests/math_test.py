import pytest

def add_numbers(*args):
    return sum(args)


# Сложение двух простых положительных чисел
@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (10, 15, 25),
    (150, 5, 155),
])
def test_two_numbers(a, b, expected):
    assert add_numbers(a, b) == expected


# Сложение трёх и более чисел с разными знаками
@pytest.mark.parametrize("numbers, expected", [
    ([-1, 2, 3], 4),
    ([-1, 2, -3, 4, -2], 0),
    ([1, -2, 3, -4, -5, 2, -6], -11),

])
def test_mixed_numbers(numbers, expected):
    assert add_numbers(*numbers) == expected # с помощью * распаковываем список numbers в отдельные аргументы и проверяем, что рез-т совпадает с ожидаемым


# Сложение нескольких чисел, включая нули
@pytest.mark.parametrize("numbers, expected", [
    ([-1, 0, 0], -1),
    ([0, 2, -3, 4, -2], 1),
    ([1, 0, 3, 0, 0, 2, 0], 6),

])
def test_mixed_with_zero_numbers(numbers, expected):
    assert add_numbers(*numbers) == expected


# Параметризованная фикстура с теми же числами
@pytest.fixture(params=[
    ([1, 2], 3),
    ([10, 15], 25),
    ([150, 5], 155),
    ([-1, 2, 3], 4),
    ([-1, 2, -3, 4, -2], 0),
    ([1, -2, 3, -4, -5, 2, -6], -11),
    ([-1, 0, 0], -1),
    ([0, 2, -3, 4, -2], 1),
    ([1, 0, 3, 0, 0, 2, 0], 6),
])
def math_data(request):
    return request.param # возвращает список чисел для сложения и ожидаемый результат

def test_parametrized_fixture(math_data):
    numbers, expected = math_data # распаковываем полученные данные
    result = add_numbers(*numbers) # сложение чисел
    assert result == expected # проверка - верный ли рез-т
