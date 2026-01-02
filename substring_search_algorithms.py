"""
Реалізації алгоритмів пошуку підрядка:
- Алгоритм Боєра-Мура
- Алгоритм Кнута-Морріса-Пратта
- Алгоритм Рабіна-Карпа
"""


def polynomial_hash(s, base=256, modulus=101):
    """
    Повертає поліноміальний хеш рядка s.
    """
    n = len(s)
    hash_value = 0
    for i, char in enumerate(s):
        power_of_base = pow(base, n - i - 1) % modulus
        hash_value = (hash_value + ord(char) * power_of_base) % modulus
    return hash_value


def rabin_karp_search(main_string, substring):
    """
    Алгоритм Рабіна-Карпа для пошуку підрядка в тексті.

    Args:
        main_string: Основний текст для пошуку
        substring: Підрядок для пошуку

    Returns:
        Індекс першого входження підрядка або -1, якщо не знайдено
    """
    substring_length = len(substring)
    main_string_length = len(main_string)

    if substring_length > main_string_length:
        return -1

    base = 256
    modulus = 101

    substring_hash = polynomial_hash(substring, base, modulus)
    current_slice_hash = polynomial_hash(main_string[:substring_length], base, modulus)

    h_multiplier = pow(base, substring_length - 1) % modulus

    for i in range(main_string_length - substring_length + 1):
        if substring_hash == current_slice_hash:
            if main_string[i : i + substring_length] == substring:
                return i

        if i < main_string_length - substring_length:
            current_slice_hash = (
                current_slice_hash - ord(main_string[i]) * h_multiplier
            ) % modulus
            current_slice_hash = (
                current_slice_hash * base + ord(main_string[i + substring_length])
            ) % modulus
            if current_slice_hash < 0:
                current_slice_hash += modulus

    return -1


def build_shift_table(pattern):
    """
    Створити таблицю зсувів для алгоритму Боєра-Мура.
    """
    table = {}
    length = len(pattern)
    for index, char in enumerate(pattern[:-1]):
        table[char] = length - index - 1
    table.setdefault(pattern[-1], length)
    return table


def boyer_moore_search(text, pattern):
    """
    Алгоритм Боєра-Мура для пошуку підрядка в тексті.

    Args:
        text: Основний текст для пошуку
        pattern: Підрядок для пошуку

    Returns:
        Індекс першого входження підрядка або -1, якщо не знайдено
    """
    if len(pattern) > len(text):
        return -1

    shift_table = build_shift_table(pattern)
    i = 0

    while i <= len(text) - len(pattern):
        j = len(pattern) - 1

        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1

        if j < 0:
            return i

        i += shift_table.get(text[i + len(pattern) - 1], len(pattern))

    return -1


def compute_lps(pattern):
    """
    Обчислити масив LPS (Longest Prefix Suffix) для алгоритму КМП.
    """
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def knuth_morris_pratt_search(main_string, pattern):
    """
    Алгоритм Кнута-Морріса-Пратта для пошуку підрядка в тексті.

    Args:
        main_string: Основний текст для пошуку
        pattern: Підрядок для пошуку

    Returns:
        Індекс першого входження підрядка або -1, якщо не знайдено
    """
    M = len(pattern)
    N = len(main_string)

    if M > N:
        return -1

    lps = compute_lps(pattern)

    i = j = 0

    while i < N:
        if pattern[j] == main_string[i]:
            i += 1
            j += 1
        elif j != 0:
            j = lps[j - 1]
        else:
            i += 1

        if j == M:
            return i - j

    return -1


if __name__ == "__main__":
    # Тестування алгоритмів
    test_text = "Being a developer is not easy"
    test_pattern = "developer"

    print("Тестування алгоритмів пошуку підрядка:")
    print(f"Текст: {test_text}")
    print(f"Підрядок: {test_pattern}")
    print()

    pos_rk = rabin_karp_search(test_text, test_pattern)
    print(f"Rabin-Karp: позиція = {pos_rk}")

    pos_bm = boyer_moore_search(test_text, test_pattern)
    print(f"Boyer-Moore: позиція = {pos_bm}")

    pos_kmp = knuth_morris_pratt_search(test_text, test_pattern)
    print(f"Knuth-Morris-Pratt: позиція = {pos_kmp}")
