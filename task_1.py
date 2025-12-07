class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(self.size)]

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        key_hash = self.hash_function(key)
        bucket = self.table[key_hash]

        # Перевіряємо, чи ключ вже існує, і оновлюємо значення
        for i, pair in enumerate(bucket):
            if pair[0] == key:
                bucket[i] = [key, value]
                return
        
        # Якщо ключа немає, додаємо нову пару
        bucket.append([key, value])

    def get(self, key):
        key_hash = self.hash_function(key)
        bucket = self.table[key_hash]
        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        return None

    def delete(self, key):
        key_hash = self.hash_function(key)
        bucket = self.table[key_hash]
        for i, pair in enumerate(bucket):
            if pair[0] == key:
                bucket.pop(i)
                return

# Тестуємо нашу хеш-таблицю:
H = HashTable(5)
H.insert("apple", 10)
H.insert("orange", 20)
H.insert("banana", 30)
H.insert("mango", 40)

print(H.get("apple"))   # Виведе: 10
print(H.get("orange"))  # Виведе: 20
print(H.get("banana"))  # Виведе: 30

H.delete("apple")
print(H.get("apple"))   # Виведе: None
print(H.table)          # Покаже стан таблиці після видалення
