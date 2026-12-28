"""Навчальна програма: обчислення факторіала цілого числа."""

def factorial(n: int) -> int:
    """Повертає n! для невід'ємного n."""
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result


if __name__ == "__main__":
    number = int(input("Введіть ціле число: "))
    if number < 0:
        print("Факторіал визначено лише для невід'ємних чисел.")
    else:
        print(f"{number}! = {factorial(number)}")
