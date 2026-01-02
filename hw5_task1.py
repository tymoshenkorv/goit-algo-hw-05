# Завдання 1:

# Код виконується, і метод delete видаляє задану пару ключ-значення в таблиці HashTable.
class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(self.size)]

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        key_hash = self.hash_function(key)
        key_value = [key, value]

        if self.table[key_hash] is None:
            self.table[key_hash] = list([key_value])
            return True
        else:
            for pair in self.table[key_hash]:
                if pair[0] == key:
                    pair[1] = value
                    return True
            self.table[key_hash].append(key_value)
            return True

    def get(self, key):
        key_hash = self.hash_function(key)
        if self.table[key_hash] is not None:
            for pair in self.table[key_hash]:
                if pair[0] == key:
                    return pair[1]
        return None

    def delete(self, key):
        """Видаляє пару ключ-значення з хеш-таблиці.

        Args:
            key: Ключ для видалення

        Returns:
            True, якщо ключ знайдено і видалено, False в іншому випадку
        """
        key_hash = self.hash_function(key)
        bucket = self.table[key_hash]

        if bucket is not None:
            for i, pair in enumerate(bucket):
                if pair[0] == key:
                    bucket.pop(i)
                    return True
        return False


# Тестуємо нашу хеш-таблицю:
H = HashTable(5)
H.insert("apple", 10)
H.insert("orange", 20)
H.insert("banana", 30)

print(H.get("apple"))  # Виведе: 10
print(H.get("orange"))  # Виведе: 20
print(H.get("banana"))  # Виведе: 30

# Тестуємо метод delete:
print("\nТестування методу delete:")
print(f"Видалення 'orange': {H.delete('orange')}")  # Виведе: True
print(f"Отримання 'orange': {H.get('orange')}")  # Виведе: None
print(f"Видалення 'grape': {H.delete('grape')}")  # Виведе: False (не існує)
print(f"Отримання 'apple': {H.get('apple')}")  # Виведе: 10 (залишився)
print(f"Отримання 'banana': {H.get('banana')}")  # Виведе: 30 (залишився)
