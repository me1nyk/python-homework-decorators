import functools


def track_visits(func):
    """
    Декоратор, який рахує, скільки разів викликали задекоровану функцію,
    і щоразу друкує "Page viewed {N} times". Використай nonlocal -
    той самий патерн, що й у вікторині з балами на уроці.

    Кожна ОКРЕМА задекорована функція повинна мати свій власний,
    незалежний лічильник.

    Приклад:
    @track_visits
    def show_page():
        return "Welcome!"

    show_page()  # Page viewed 1 times
    show_page()  # Page viewed 2 times
    """
    count = 0

    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1
        print (f"Page viewed {count} times")
        result = func(*args, **kwargs)
        return result
    return wrapper
