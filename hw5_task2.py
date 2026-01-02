# Завдання 2

# Реалізуйте двійковий пошук для відсортованого масиву з дробовими числами. Написана функція для двійкового пошуку повинна повертати кортеж,
# де першим елементом є кількість ітерацій, потрібних для знаходження елемента. Другим елементом має бути "верхня межа" — це найменший елемент,
# який є більшим або рівним заданому значенню.
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    iterations = 0
    upper_bound = None

    while left <= right:
        iterations += 1
        mid = (left + right) // 2

        if arr[mid] < target:
            left = mid + 1
        else:
            upper_bound = arr[mid]
            right = mid - 1

    return (iterations, upper_bound)


# Приклад використання:
sorted_array = [1.1, 2.3, 3.5, 4.7, 5.9]
target_value = 4.0
result = binary_search(sorted_array, target_value)
print(
    f"Ітерації: {result[0]}, Верхня межа: {result[1]}"
)  # Ітерації: X, Верхня межа: 4.7
# (де X - кількість ітерацій, необхідних для знаходження верхньої межі)


sorted_array = [1.1, 2.3, 3.5, 4.0, 5.0, 5.9]
target_value = 4.0
result = binary_search(sorted_array, target_value)
print(
    f"Ітерації: {result[0]}, Верхня межа: {result[1]}")