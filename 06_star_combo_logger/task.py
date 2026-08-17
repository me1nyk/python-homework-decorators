import functools
import time


def combo_logger(func):
    """
    Декоратор, що поєднує кілька речей одразу:
    1. Друкує "Called {назва} with args={args}, kwargs={kwargs}" ДО виклику
    2. Заміряє час виконання (time.perf_counter())
    3. Друкує "Result: {результат}" ПІСЛЯ виклику
    4. Друкує "{назва} took {час:.4f} seconds"
    5. Повертає результат

    Приклад:
    @combo_logger
    def multiply(a, b):
        return a * b

    multiply(3, 4)
    # Called multiply with args=(3, 4), kwargs={}
    # Result: 12
    # multiply took 0.0000 seconds
    # -> 12
    """

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Called {func.__name__} with args={args}, kwargs={kwargs}")

        start = time.perf_counter()

        result = func(*args, **kwargs)

        end = time.perf_counter()

        print(f"Result: {result}")
        print(f"{func.__name__} took {end - start:.4f} seconds")

        return result

    return wrapper

# Приклад
@combo_logger
def multiply(a, b):
    return a * b

print(multiply(30, 45678))