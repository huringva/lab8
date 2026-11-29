import time


def power_recursive(base: float, exp: int) -> float:
    """Рекурсивное возведение в степень."""
    if exp == 0:
        return 1
    if exp < 0:
        return 1 / power_recursive(base, -exp)
    return base * power_recursive(base, exp - 1)


def power_iterative(base: float, exp: int) -> float:
    """Итеративное возведение в степень (через цикл)."""
    result = 1
    for _ in range(abs(exp)):
        result *= base
    return result if exp >= 0 else 1 / result


def compare_performance(base: float, exp: int):
    """Сравнивает производительность трех методов."""
    print(f"\n--- Сравнение для {base} в степени {exp} ---")

    # 1. Рекурсивный метод
    start = time.perf_counter()
    res_rec = power_recursive(base, exp)
    time_rec = time.perf_counter() - start

    # 2. Итеративный метод
    start = time.perf_counter()
    res_iter = power_iterative(base, exp)
    time_iter = time.perf_counter() - start

    # 3. Встроенный метод (оператор **)
    start = time.perf_counter()
    res_builtin = base ** exp
    time_builtin = time.perf_counter() - start

    print(f"Рекурсия: {time_rec:.6f} сек (Результат: {res_rec:.2f})")
    print(f"Итерация: {time_iter:.6f} сек (Результат: {res_iter:.2f})")
    print(f"Встроенный **: {time_builtin:.6f} сек (Результат: {res_builtin:.2f})")
    print("Вывод: Встроенный метод работает на языке C и всегда быстрее.")