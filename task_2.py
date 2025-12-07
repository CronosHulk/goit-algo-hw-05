def binary_search_with_upper_bound(arr, target):
    """
    Виконує двійковий пошук у відсортованому масиві дробових чисел.

    Args:
        arr (list[float]): Відсортований масив дробових чисел.
        target (float): Значення для пошуку.

    Returns:
        tuple: Кортеж, де:
            - Перший елемент (int): кількість ітерацій.
            - Другий елемент (float or None): "верхня межа" - найменший елемент,
                який є більшим або рівним заданому значенню.
                Якщо такого елемента немає, повертає None.
    """
    low = 0
    high = len(arr) - 1
    iterations = 0
    upper_bound = None

    while low <= high:
        iterations += 1
        mid = low + (high - low) // 2
        
        if arr[mid] < target:
            low = mid + 1
        else:
            upper_bound = arr[mid]
            high = mid - 1
            
    return (iterations, upper_bound)


sorted_floats = [0.5, 1.2, 2.5, 3.1, 4.8, 5.4, 6.9, 7.2]

# 1. Пошук існуючого елемента
target_value = 3.1
result = binary_search_with_upper_bound(sorted_floats, target_value)
print(f"Шукаємо {target_value}. Результат: ітерацій - {result[0]}, верхня межа - {result[1]}")

# 2. Пошук неіснуючого елемента (є верхня межа в масиві)
target_value = 3.5
result = binary_search_with_upper_bound(sorted_floats, target_value)
print(f"Шукаємо {target_value}. Результат: ітерацій - {result[0]}, верхня межа - {result[1]}")

# 3. Пошук значення, більшого за всі елементи масиву
target_value = 10.0
result = binary_search_with_upper_bound(sorted_floats, target_value)
print(f"Шукаємо {target_value}. Результат: ітерацій - {result[0]}, верхня межа - {result[1]}")