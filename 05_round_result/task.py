import functools


def round_result(func):
    """
    Декоратор, який бере РЕЗУЛЬТАТ функції (число) і округлює його
    до 2 знаків після коми (round(result, 2)) перед тим, як повернути.

    Приклад:
    @round_result
    def divide(a, b):
        return a / b

    divide(10, 3) -> 3.33
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        result = round(result, 2)
        return result
    return wrapper
