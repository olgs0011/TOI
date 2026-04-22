class LinearHashTable:
    def __init__(self, m):
        self.M = m  # Размер таблицы
        self.table = [None] * m  # Таблица TABLE[i]
        self.N = 0  # Количество занятых узлов

    def hash_function(self, k):
        return k % self.M

    def search_and_insert(self, k):
        # L1: Хеширование
        i = self.hash_function(k)

        # Цикл поиска (Шаги L2 и L3)
        while True:
            # L2: Сравнение
            if self.table[i] is None:
                # Узел пуст, переходим к вставке (L4)
                break
            if self.table[i] == k:
                # Ключ найден, алгоритм успешно завершается
                return f"Ключ {k} найден в позиции {i}"

            # L3: Переход к следующему
            i -= 1
            if i < 0:
                i += self.M  # Закольцовывание таблицы

        # L4: Вставка
        if self.N == self.M - 1:
            # Условие переполнения: N = M - 1
            raise OverflowError("Хеш-таблица переполнена!")

        self.N += 1
        self.table[i] = k
        return f"Ключ {k} вставлен в позицию {i}"

if __name__ == "__main__":
    ht = LinearHashTable(9)
    keys = [18, 10, 2, 20, 3]
    for key in keys:
        print(ht.search_and_insert(key))

    print("\nТекущее состояние таблицы:", ht.table)