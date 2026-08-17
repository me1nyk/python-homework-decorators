import functools
import datetime


def timestamp(func):
    """
    Декоратор, який перед викликом функції друкує поточну дату й час
    у форматі "[дата_і_час] Running {назва_функції}", а потім викликає
    функцію як звичайно і повертає її результат.

    Використай datetime.datetime.now() і func.__name__.

    Приклад:
    @timestamp
    def get_price():
        return 100

    get_price()
    # [2026-08-06 11:02:53.417321] Running get_price
    # -> 100
    """

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        now = datetime.datetime.now()
        print(f"[{now}] Running {func.__name__}")

        result = func(*args, **kwargs)
        return result

    return wrapper

# приклад
@timestamp
def get_price():
    return 100


print(get_price())