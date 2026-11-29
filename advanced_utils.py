from functools import lru_cache

# --- Задание 4: Мемоизация (Кэширование) ---

@lru_cache(maxsize=None) # Этот декоратор автоматически кэширует результаты
def fibonacci_cached(n: int) -> int:
    """Рекурсивная функция Фибоначчи с кэшированием."""
    if n <= 1:
        return n
    return fibonacci_cached(n - 1) + fibonacci_cached(n - 2)

# --- Задание 5: Лямбда-выражения ---

def sort_strings_with_lambda(words: list) -> list:
    """
    Сортирует список строк по длине, а при равенстве — по алфавиту.
    Используется лямбда-выражение в качестве ключа сортировки.
    """
    # key=lambda w: (len(w), w) — сортируем по кортежу: сначала длина, потом само слово
    return sorted(words, key=lambda w: (len(w), w))