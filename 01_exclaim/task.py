import functools


def exclaim(func):
    """
    Декоратор, який бере РЕЗУЛЬТАТ функції (рядок) і додає "!!!" в кінець.

    Приклад:
    @exclaim
    def get_message():
        return "great job"

    get_message() -> "great job!!!"
    """

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result + "!!!"

    return wrapper


# приклад
@exclaim
def get_message():
    return "Hello"


print(get_message())