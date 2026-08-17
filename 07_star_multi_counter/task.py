import functools


def multi_counter(func):
    """
    Декоратор, що поєднує closure-стан і зміну результату одночасно:
    рахує (nonlocal), скільки разів викликали функцію, і повертає
    рядок у форматі "{результат} (called {N} times)".

    Приклад:
    @multi_counter
    def get_status():
        return "OK"

    get_status() -> "OK (called 1 times)"
    get_status() -> "OK (called 2 times)"
    """
    count = 0

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        nonlocal count

        count += 1

        result = func(*args, **kwargs)

        return f"{result} (called {count} times)"

    return wrapper


@multi_counter
def get_status():
    return "OK"


print(get_status())
print(get_status())
print(get_status())