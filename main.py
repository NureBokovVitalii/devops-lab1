"""Навчальна програма: обчислення факторіала цілого числа."""

import math


def read_number() -> int:
    """Читає ціле невід'ємне число або завершує програму з повідомленням."""
    raw = input("Введіть ціле число: ")
    try:
        value = int(raw)
    except ValueError as exc:
        raise SystemExit("Помилка: потрібно ввести ціле число.") from exc
    if value < 0:
        raise SystemExit("Помилка: число має бути невід'ємним.")
    return value


def factorial(n: int) -> int:
    """Повертає n!; для великих n використовує оптимізовану реалізацію math."""
    return math.factorial(n)


if __name__ == "__main__":
    number = read_number()
    print(f"{number}! = {factorial(number)}")
