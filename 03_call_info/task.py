import functools


def call_info(func):
    """
    Декоратор, який перед викликом функції друкує, з якими аргументами
    її викликають, у форматі:
    "Called {назва_функції} with args={args}, kwargs={kwargs}"
    Потім викликає функцію як звичайно і повертає результат.

    Приклад:
    @call_info
    def add(a, b):
        return a + b

    add(2, 3)
    # Called add with args=(2, 3), kwargs={}
    # -> 5
    """

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Called {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        return result

    return wrapper

# приклад
@call_info
def add(a, b):
    return a + b

result= add(2, 3)
print(result)