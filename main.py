import geometry
import power_utils
import advanced_utils


def main():
    while True:
        print("\n" + "=" * 40)
        print("ГЛАВНОЕ МЕНЮ:")
        print("1. Геометрия (Площади фигур)")
        print("2. Возведение в степень (Сравнение)")
        print("3. Числа Фибоначчи (Мемоизация)")
        print("4. Сортировка строк (Лямбда)")
        print("0. Выход")

        choice = input("Выберите пункт: ")

        if choice == "0":
            print("Выход из программы.")
            break

        elif choice == "1":
            print("\n--- Геометрия ---")
            print("a) Круг\nb) Прямоугольник\nc) Треугольник")
            shape = input("Выберите фигуру: ")

            # Задание 6: Обработка исключений при вводе данных
            try:
                if shape == "a":
                    r = float(input("Введите радиус: "))
                    # Вызов с параметром по умолчанию
                    area = geometry.circle_area(r)
                    print(f"Площадь круга: {area:.2f}")

                elif shape == "b":
                    w = float(input("Введите ширину: "))
                    h = float(input("Введите высоту: "))
                    area = geometry.rectangle_area(w, h)
                    print(f"Площадь прямоугольника: {area:.2f}")

                elif shape == "c":
                    a = float(input("Введите сторону a: "))
                    b = float(input("Введите сторону b: "))
                    c = float(input("Введите сторону c: "))
                    area = geometry.triangle_area(a, b, c)
                    print(f"Площадь треугольника: {area:.2f}")
            except ValueError as e:
                print(f"ОШИБКА: {e}")  # Ловим наши исключения из модуля

        elif choice == "2":
            print("\n--- Возведение в степень ---")
            try:
                base = float(input("Введите основание: "))
                exp = int(input("Введите целую степень: "))
                power_utils.compare_performance(base, exp)
            except ValueError:
                print("ОШИБКА: Введите корректные числа.")

        elif choice == "3":
            print("\n--- Фибоначчи ---")
            try:
                n = int(input("Введите N (номер числа Фибоначчи): "))
                if n < 0:
                    raise ValueError("N должно быть >= 0")
                print(f"F({n}) = {advanced_utils.fibonacci_cached(n)}")
            except ValueError as e:
                print(f"ОШИБКА: {e}")

        elif choice == "4":
            print("\n--- Сортировка строк ---")
            # Пример списка слов
            words = ["banana", "apple", "cat", "elephant", "dog", "ant"]
            print(f"Исходный список: {words}")
            sorted_words = advanced_utils.sort_strings_with_lambda(words)
            print(f"Отсортированный: {sorted_words}")


if __name__ == "__main__":
    main()