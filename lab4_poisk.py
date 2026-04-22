def quick_sequential_search(arr, key):
    n = len(arr)

    # 1. Создаем копию списка (чтобы не портить оригинал)
    # и добавляем в конец "барьер" — искомый элемент
    arr_with_sentinel = list(arr)
    arr_with_sentinel.append(key)

    print(f"ПОИСК")
    print(f"Исходный массив: {arr}")
    print(f"Массив с барьером на позиции {n}: {arr_with_sentinel}")
    print(f"Ищем число: {key}")

    # 2. Основной цикл (Алгоритм Q)
    i = 0
    while arr_with_sentinel[i] != key:
        i += 1

    # 3. Проверяем, где остановился цикл
    # Если i < n, значит мы нашли элемент в реальных данных
    # Если i == n, значит мы дошли до нашего искусственного барьера
    if i < n:
        print(f"Результат: Элемент найден на индексе {i}")
        return i
    else:
        print(f"Результат: Элемент не найден в исходном массиве")
        return -1


# Тестирование
if __name__ == "__main__":
    my_list = [15, 24, 48, 10, 33, 5]
    search_key = int(input("Введите число для поиска: "))

    result = quick_sequential_search(my_list, search_key)