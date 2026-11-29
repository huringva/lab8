# ==========================================
# БЛОК 1: ИМИТАЦИЯ МОДУЛЯ (наши функции)
# Обычно это хранится в отдельном файле string_utils.py
# ==========================================

def is_palindrome(text: str) -> bool:
    """
    Проверяет, является ли строка палиндромом.
    Игнорирует пробелы, знаки препинания и регистр.
    """
    # Оставляем только буквы/цифры и переводим в нижний регистр
    clean_text = "".join(char.lower() for char in text if char.isalnum())
    # Сравниваем с перевернутой строкой
    return clean_text == clean_text[::-1]


def is_anagram(text1: str, text2: str) -> bool:
    """
    Проверяет, являются ли две строки анаграммами.
    """
    # Очищаем обе строки
    clean1 = "".join(char.lower() for char in text1 if char.isalnum())
    clean2 = "".join(char.lower() for char in text2 if char.isalnum())

    # Если длина разная — это не анаграмма
    if len(clean1) != len(clean2):
        return False

    # Сортируем буквы и сравниваем
    return sorted(clean1) == sorted(clean2)


def count_words(text: str) -> int:
    """
    Считает количество слов в тексте.
    """
    # Разбиваем по пробелам и считаем длину списка
    words = text.split()
    return len(words)


# ==========================================
# БЛОК 2: ОСНОВНАЯ ПРОГРАММА (тестирование)
# ==========================================

print("--- 1. Проверка на палиндром ---")
text1 = "А роза упала на лапу Азора"
text2 = "Привет, мир!"
print(f"'{text1}' -> {is_palindrome(text1)}")  # True
print(f"'{text2}' -> {is_palindrome(text2)}")  # False

print("\n--- 2. Проверка на анаграмму ---")
word1 = "Listen"
word2 = "Silent"
word3 = "Hello"
print(f"'{word1}' и '{word2}' -> {is_anagram(word1, word2)}")  # True
print(f"'{word1}' и '{word3}' -> {is_anagram(word1, word3)}")  # False

print("\n--- 3. Подсчет слов ---")
sentence = "Python — это очень мощный язык программирования"
print(f"Текст: '{sentence}'")
print(f"Количество слов: {count_words(sentence)}")  # 6