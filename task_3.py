import timeit

# --- Реалізація алгоритмів ---

def boyer_moore_search(text, pattern):
    """
    Реалізація алгоритму Боєра-Мура для пошуку підрядка.
    """
    m = len(pattern)
    n = len(text)
    if m == 0:
        return 0
    if n < m:
        return -1

    # Таблиця зміщень для "поганого символу"
    bad_char = {}
    for i in range(m):
        bad_char[pattern[i]] = i

    s = 0  # зміщення шаблону відносно тексту
    while s <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == text[s + j]:
            j -= 1

        if j < 0:
            return s  # Знайдено
        else:
            # Зміщуємо шаблон так, щоб "поганий символ" у тексті
            # збігся з останнім входженням цього символу в шаблон
            char_shift = bad_char.get(text[s + j], -1)
            s += max(1, j - char_shift)
    return -1 # Не знайдено

def kmp_search(text, pattern):
    """
    Реалізація алгоритму Кнута-Морріса-Пратта для пошуку підрядка.
    """
    def compute_lps(pattern):
        m = len(pattern)
        lps = [0] * m
        length = 0
        i = 1
        while i < m:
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

    m = len(pattern)
    n = len(text)
    if m == 0:
        return 0
    if n < m:
        return -1

    lps = compute_lps(pattern)
    i = 0  # індекс для тексту
    j = 0  # індекс для шаблону
    while i < n:
        if pattern[j] == text[i]:
            i += 1
            j += 1
        if j == m:
            return i - j # Знайдено
        elif i < n and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1 # Не знайдено

def rabin_karp_search(text, pattern):
    """
    Реалізація алгоритму Рабіна-Карпа для пошуку підрядка.
    """
    d = 256  # кількість символів в алфавіті
    q = 101  # просте число
    m = len(pattern)
    n = len(text)
    if m == 0:
        return 0
    if n < m:
        return -1

    p = 0  # хеш для шаблону
    t = 0  # хеш для поточного вікна тексту
    h = 1

    for i in range(m - 1):
        h = (h * d) % q

    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for i in range(n - m + 1):
        if p == t:
            if text[i:i+m] == pattern:
                return i # Знайдено
        if i < n - m:
            t = (d * (t - ord(text[i]) * h) + ord(text[i + m])) % q
            if t < 0:
                t = t + q
    return -1 # Не знайдено


# --- Блок тестування ---

def run_search_benchmark(file_path, existing_substring, fake_substring):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Помилка: Файл '{file_path}' не знайдено.")
        return

    algorithms = {
        "Боєра-Мура": boyer_moore_search,
        "Кнута-Морріса-Пратта": kmp_search,
        "Рабіна-Карпа": rabin_karp_search
    }

    print(f"\n--- Тестування на файлі: {file_path} ---")
    for name, func in algorithms.items():
        # Тест на існуючому підрядку
        time_existing = timeit.timeit(lambda: func(text, existing_substring), number=100)
        # Тест на вигаданому підрядку
        time_fake = timeit.timeit(lambda: func(text, fake_substring), number=100)
        print(f"Алгоритм: {name}")
        print(f"  Час пошуку існуючого підрядка: {time_existing:.6f} сек")
        print(f"  Час пошуку вигаданого підрядка: {time_fake:.6f} сек")

# Визначення підрядків для тестування
existing_substring_1 = "алгоритми та структури даних"
fake_substring_1 = "машинне навчання"
existing_substring_2 = "структури даних для реалізації бази даних"
fake_substring_2 = "квантові обчислення"

run_search_benchmark("story_1.txt", existing_substring_1, fake_substring_1)
run_search_benchmark("story_2.txt", existing_substring_2, fake_substring_2)
