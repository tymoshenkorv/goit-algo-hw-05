"""
Завдання 3

Порівняння ефективності алгоритмів пошуку підрядка:
- Боєра-Мура
- Кнута-Морріса-Пратта
- Рабіна-Карпа

Аналіз проводиться на основі двох текстових файлів (article1.txt, article2.txt).
"""

import timeit
from substring_search_algorithms import (
    boyer_moore_search,
    knuth_morris_pratt_search,
    rabin_karp_search,
)


def measure_search_time(search_algorithm, text, pattern, number=1000):
    """
    Вимірює час виконання алгоритму пошуку підрядка.

    Args:
        search_algorithm: Функція алгоритму пошуку
        text: Текст для пошуку
        pattern: Підрядок для пошуку
        number: Кількість повторень для вимірювання часу

    Returns:
        Середній час виконання в секундах
    """
    timer = timeit.Timer(lambda: search_algorithm(text, pattern))
    total_time = timer.timeit(number=number)
    return total_time / number


def analyze_search_algorithms(text, existing_pattern, non_existing_pattern):
    """
    Аналізує ефективність алгоритмів пошуку підрядка.

    Args:
        text: Текст для пошуку
        existing_pattern: Підрядок, що існує в тексті
        non_existing_pattern: Підрядок, що не існує в тексті

    Returns:
        Словник з результатами вимірювань для кожного алгоритму
    """
    algorithms = {
        "Boyer-Moore": boyer_moore_search,
        "Knuth-Morris-Pratt": knuth_morris_pratt_search,
        "Rabin-Karp": rabin_karp_search,
    }

    results = {}

    print("Аналіз для підрядків:")
    print(
        f"  Існуючий: '{existing_pattern[:50]}...' ({len(existing_pattern)} символів)"
    )
    print(f"  Неіснуючий: '{non_existing_pattern}'")
    print()

    for name, algorithm in algorithms.items():
        print(f"Вимірювання {name}...")
        time_existing = measure_search_time(algorithm, text, existing_pattern)
        time_non_existing = measure_search_time(algorithm, text, non_existing_pattern)

        results[name] = {
            "existing_pattern_time": time_existing,
            "non_existing_pattern_time": time_non_existing,
        }

    return results


def find_fastest_algorithm(results):
    """
    Визначає найшвидший алгоритм на основі результатів.

    Args:
        results: Словник з результатами вимірювань

    Returns:
        Кортеж (назва_алгоритму_для_існуючого, назва_алгоритму_для_неіснуючого)
    """
    fastest_existing = min(results.items(), key=lambda x: x[1]["existing_pattern_time"])
    fastest_non_existing = min(
        results.items(), key=lambda x: x[1]["non_existing_pattern_time"]
    )

    return fastest_existing[0], fastest_non_existing[0]


def create_markdown_report(results_article1, results_article2):
    """
    Створює звіт у форматі Markdown з результатами аналізу.
    """
    markdown = """# Порівняння алгоритмів пошуку підрядка

## Вступ

У цьому дослідженні порівнюється ефективність трьох алгоритмів пошуку підрядка:
- **Алгоритм Боєра-Мура** (Boyer-Moore)
- **Алгоритм Кнута-Морріса-Пратта** (Knuth-Morris-Pratt, KMP)
- **Алгоритм Рабіна-Карпа** (Rabin-Karp)

Тестування проводилося на двох текстових файлах (article1.txt та article2.txt).
Для кожного тексту вимірювався час пошуку:
1. Підрядка, що **існує** в тексті
2. Підрядка, що **не існує** в тексті (вигаданого)

## Результати для Article 1

### Таблиця результатів

| Алгоритм | Існуючий підрядок (сек) | Неіснуючий підрядок (сек) |
|----------|-------------------------|---------------------------|
"""

    for algo, times in results_article1.items():
        markdown += f"| {algo} | {times['existing_pattern_time']:.8f} | {times['non_existing_pattern_time']:.8f} |\n"

    fastest_existing_1, fastest_non_existing_1 = find_fastest_algorithm(
        results_article1
    )

    markdown += f"""
### Висновки для Article 1

- **Найшвидший для існуючого підрядка**: {fastest_existing_1}
- **Найшвидший для неіснуючого підрядка**: {fastest_non_existing_1}

## Результати для Article 2

### Таблиця результатів

| Алгоритм | Існуючий підрядок (сек) | Неіснуючий підрядок (сек) |
|----------|-------------------------|---------------------------|
"""

    for algo, times in results_article2.items():
        markdown += f"| {algo} | {times['existing_pattern_time']:.8f} | {times['non_existing_pattern_time']:.8f} |\n"

    fastest_existing_2, fastest_non_existing_2 = find_fastest_algorithm(
        results_article2
    )

    markdown += f"""
### Висновки для Article 2

- **Найшвидший для існуючого підрядка**: {fastest_existing_2}
- **Найшвидший для неіснуючого підрядка**: {fastest_non_existing_2}

## Загальні результати

### Сумарний час виконання

| Алгоритм | Загальний час (існуючі) | Загальний час (неіснуючі) | Середній час |
|----------|-------------------------|---------------------------|--------------|
"""

    total_results = {}
    for algo in results_article1.keys():
        total_existing = (
            results_article1[algo]["existing_pattern_time"]
            + results_article2[algo]["existing_pattern_time"]
        )
        total_non_existing = (
            results_article1[algo]["non_existing_pattern_time"]
            + results_article2[algo]["non_existing_pattern_time"]
        )
        avg_time = (total_existing + total_non_existing) / 2
        total_results[algo] = {
            "total_existing": total_existing,
            "total_non_existing": total_non_existing,
            "average": avg_time,
        }
        markdown += f"| {algo} | {total_existing:.8f} | {total_non_existing:.8f} | {avg_time:.8f} |\n"

    # Визначаємо загального переможця
    overall_fastest = min(total_results.items(), key=lambda x: x[1]["average"])

    markdown += f"""
## Загальні висновки

### Найефективніший алгоритм

**{overall_fastest[0]}** показав найкращі результати в цілому зі середнім часом виконання {overall_fastest[1]["average"]:.8f} секунд.

### Детальний аналіз

"""

    # Аналіз кожного алгоритму
    for algo in results_article1.keys():
        markdown += f"""
#### {algo}

- **Характеристика**: """

        if algo == "Boyer-Moore":
            markdown += """Ефективний для пошуку в текстах природної мови, особливо з довгими підрядками.
  Використовує таблицю зсувів для пропуску неспівпадаючих частин тексту."""
        elif algo == "Knuth-Morris-Pratt":
            markdown += """Оптимальний для випадків, коли підрядок містить повторювані патерни.
  Використовує попередньо обчислений масив LPS для уникнення повторних порівнянь."""
        else:  # Rabin-Karp
            markdown += """Використовує хешування для швидкого порівняння.
  Ефективний для пошуку множинних патернів одночасно."""

        markdown += f"""
- **Продуктивність на Article 1**:
  - Існуючий підрядок: {results_article1[algo]["existing_pattern_time"]:.8f} сек
  - Неіснуючий підрядок: {results_article1[algo]["non_existing_pattern_time"]:.8f} сек
- **Продуктивність на Article 2**:
  - Існуючий підрядок: {results_article2[algo]["existing_pattern_time"]:.8f} сек
  - Неіснуючий підрядок: {results_article2[algo]["non_existing_pattern_time"]:.8f} сек
- **Середній час**: {total_results[algo]["average"]:.8f} сек
"""

    markdown += """
### Підсумок

На основі проведених експериментів можна зробити наступні висновки:

1. **Для текстів природної мови** всі три алгоритми показують різну ефективність залежно від:
   - Довжини тексту
   - Довжини підрядка для пошуку
   - Наявності або відсутності підрядка в тексті

2. **Відмінності в часі виконання** між алгоритмами можуть варіюватися залежно від:
   - Структури тексту
   - Розташування шуканого підрядка
   - Кількості повторень символів у патерні

3. **Практичні рекомендації**:
   - Для коротких текстів різниця між алгоритмами може бути несуттєвою
   - Для довгих текстів та складних патернів вибір алгоритму може значно вплинути на продуктивність
   - Алгоритм Boyer-Moore часто показує кращі результати на практиці для пошуку в текстах природної мови

## Методологія

- **Кількість повторень**: 1000 ітерацій для кожного виміру
- **Метод вимірювання**: Python timeit module
- **Обчислення**: середній час виконання однієї ітерації
- **Тестові підрядки**:
  - Article 1: існуючий підрядок з тексту та вигаданий підрядок
  - Article 2: існуючий підрядок з тексту та вигаданий підрядок
"""

    return markdown


if __name__ == "__main__":
    print("=" * 80)
    print("ПОРІВНЯННЯ АЛГОРИТМІВ ПОШУКУ ПІДРЯДКА")
    print("=" * 80)
    print()

    # Завантажуємо тексти з файлів
    print("Завантаження текстових файлів...")
    with open("article1.txt", "r", encoding="utf-8") as f:
        article1 = f.read()

    with open("article2.txt", "r", encoding="utf-8") as f:
        article2 = f.read()

    print(f"Article 1: {len(article1)} символів")
    print(f"Article 2: {len(article2)} символів")
    print()

    # Визначаємо підрядки для пошуку в Article 1
    # Існуючий підрядок - реальний текст зі статті
    existing_pattern1 = "алгоритми сортування"
    # Вигаданий підрядок
    non_existing_pattern1 = "xyz123абвгдеё"

    # Визначаємо підрядки для пошуку в Article 2
    existing_pattern2 = "структури даних"
    non_existing_pattern2 = "qwerty999фіфа"

    # Аналізуємо алгоритми для першої статті
    print("=" * 80)
    print("АНАЛІЗ ДЛЯ ARTICLE 1")
    print("=" * 80)
    results_article1 = analyze_search_algorithms(
        article1, existing_pattern1, non_existing_pattern1
    )

    print("\nРезультати для Article 1:")
    print("-" * 80)
    for algo, times in results_article1.items():
        print(
            f"{algo:25} | Існуючий: {times['existing_pattern_time']:.8f} сек | "
            f"Неіснуючий: {times['non_existing_pattern_time']:.8f} сек"
        )

    fastest_ex1, fastest_nex1 = find_fastest_algorithm(results_article1)
    print(f"\nНайшвидший для існуючого: {fastest_ex1}")
    print(f"Найшвидший для неіснуючого: {fastest_nex1}")

    # Аналізуємо алгоритми для другої статті
    print("\n" + "=" * 80)
    print("АНАЛІЗ ДЛЯ ARTICLE 2")
    print("=" * 80)
    results_article2 = analyze_search_algorithms(
        article2, existing_pattern2, non_existing_pattern2
    )

    print("\nРезультати для Article 2:")
    print("-" * 80)
    for algo, times in results_article2.items():
        print(
            f"{algo:25} | Існуючий: {times['existing_pattern_time']:.8f} сек | "
            f"Неіснуючий: {times['non_existing_pattern_time']:.8f} сек"
        )

    fastest_ex2, fastest_nex2 = find_fastest_algorithm(results_article2)
    print(f"\nНайшвидший для існуючого: {fastest_ex2}")
    print(f"Найшвидший для неіснуючого: {fastest_nex2}")

    # Підсумовуємо результати для обох статей
    print("\n" + "=" * 80)
    print("ЗАГАЛЬНІ РЕЗУЛЬТАТИ")
    print("=" * 80)

    total_results = {}
    for algo in results_article1.keys():
        total_existing_time = (
            results_article1[algo]["existing_pattern_time"]
            + results_article2[algo]["existing_pattern_time"]
        )
        total_non_existing_time = (
            results_article1[algo]["non_existing_pattern_time"]
            + results_article2[algo]["non_existing_pattern_time"]
        )
        avg_time = (total_existing_time + total_non_existing_time) / 2

        total_results[algo] = {
            "total_existing_pattern_time": total_existing_time,
            "total_non_existing_pattern_time": total_non_existing_time,
            "average": avg_time,
        }

    print()
    for algo, times in total_results.items():
        print(
            f"{algo:25} | Всього (існуючі): {times['total_existing_pattern_time']:.8f} сек | "
            f"Всього (неіснуючі): {times['total_non_existing_pattern_time']:.8f} сек | "
            f"Середній: {times['average']:.8f} сек"
        )

    overall_fastest = min(total_results.items(), key=lambda x: x[1]["average"])
    print(f"\n🏆 ЗАГАЛЬНИЙ ПЕРЕМОЖЕЦЬ: {overall_fastest[0]}")
    print(f"   Середній час: {overall_fastest[1]['average']:.8f} сек")

    # Створюємо Markdown звіт
    print("\n" + "=" * 80)
    print("Створення Markdown звіту...")
    markdown_content = create_markdown_report(results_article1, results_article2)

    with open("search_algorithms_comparison.md", "w", encoding="utf-8") as f:
        f.write(markdown_content)

    print("✅ Звіт збережено у файл: search_algorithms_comparison.md")
    print("=" * 80)
