"""Навчальна програма: обчислення факторіала цілого числа."""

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
    """Повертає n! для невід'ємного n."""
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result


if __name__ == "__main__":
    number = read_number()
    print(f"{number}! = {factorial(number)}")
