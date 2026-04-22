def knuth_with_logs(arr):
    stack = []
    l, r = 0, len(arr) - 1
    step = 1

    while True:
        if l < r:
            print(f"\nШАГ {step}")
            print(f"Текущий подмассив: {arr[l:r + 1]} (индексы {l}...{r})")

            opor = arr[l]
            i = l + 1
            j = r
            print(f"Опорный элемент (opor): {opor}")

            # Процесс разделения
            while True:
                while i <= r and arr[i] < opor:
                    i += 1
                while j >= l and arr[j] > opor:
                    j -= 1

                if i < j:
                    print(f"  Обмен: {arr[i]} <-> {arr[j]}")
                    arr[i], arr[j] = arr[j], arr[i]
                    i += 1
                    j -= 1
                else:
                    break

            # Ставим опорный элемент на место j
            print(f"  Ставим opor {opor} на его место (индекс {j})")
            arr[l], arr[j] = arr[j], arr[l]
            print(f"Массив после разделения: {arr}")

            # Логика стека
            left_len = j - l
            right_len = r - j

            if left_len > right_len:
                if left_len > 1:
                    print(f"  [Stack] Левый подмассив ({l}...{j - 1}) больше. Кладем его в стек.")
                    stack.append((l, j - 1))
                else:
                    print(f"  Левый подмассив слишком мал для стека.")
                l = j + 1
                print(f"  Переходим к сортировке меньшего (правого): {l}...{r}")
            else:
                if right_len > 1:
                    print(f"  [Stack] Правый подмассив ({j + 1}...{r}) больше. Кладем его в стек.")
                    stack.append((j + 1, r))
                else:
                    print(f"  Правый подмассив слишком мал для стека.")
                r = j - 1
                print(f"  Переходим к сортировке меньшего (левого): {l}...{r}")

            step += 1
        else:
            if not stack:
                print("\nСтек пуст. Сортировка завершена!")
                break

            old_l, old_r = l, r
            l, r = stack.pop()
            print(f"\nИзвлечение. Берем задачу из стека: индексы {l}...{r}")
            step += 1

    return arr

test_data = [503, 87, 512, 61, 908, 170, 897, 275, 653, 426, 154, 509, 400, 612, 677, 765, 703]
print(f"ИСХОДНЫЙ МАССИВ: {test_data}")

sorted_data = knuth_with_logs(test_data[:])
print(f"\nРЕЗУЛЬТАТ: {sorted_data}")