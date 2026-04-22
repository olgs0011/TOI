import heapq  # Библиотека для эффективного слияния отсортированных списков


class KnuthCascadeSorter:
    def __init__(self, data, num_tapes=4):
        self.T = num_tapes  # Общее количество лент (накопителей)
        self.initial_runs = self._get_initial_runs(data)  # Разбиваем данные на отсортированные "серии"

        # Массивы управления из Алгоритма С:
        self.A = [0] * (self.T + 1)  # Хранит количество серий в предыдущем "идеальном" состоянии
        self.AA = [0] * (self.T + 1)  # Целевое распределение серий, к которому мы стремимся сейчас
        self.D = [0] * (self.T + 1)  # Счетчик фиктивных (пустых) серий на каждой логической ленте
        self.M = [0] * (self.T + 1)  # Максимально допустимое число фиктивных серий в текущей фазе
        self.TAPE_idx = list(range(self.T + 1))  # Карта соответствия: Логическая лента -> Индекс в self.tapes
        self.tapes = [[] for _ in range(self.T + 1)]  # Сами хранилища данных (наши имитированные ленты)
        self.L = 0  # Текущий уровень распределения/слияния (аналог глубины рекурсии)

    def _get_initial_runs(self, data):
        if not data: return []
        runs, current_run = [], [data[0]]
        for i in range(1, len(data)):
            if data[i] >= data[i - 1]:
                current_run.append(data[i])
            else:
                runs.append(current_run)
                current_run = [data[i]]
        runs.append(current_run)
        print(f"ПОДГОТОВКА: Сформировано {len(runs)} исходных серий")
        return runs

    def log_state(self, step_name):
        print(f"\n>>> {step_name} (Уровень L={self.L})")
        for k in range(1, self.T + 1):
            phys = self.TAPE_idx[k]
            content = " | ".join([str(r) for r in self.tapes[phys]]) if self.tapes[phys] else "ПУСТО"
            print(f"  Лента {k} [физ.{phys}]: {content} (Фиктивных D={self.D[k]})")

    def run(self):
        # ШАГ C1: Начальная установка
        for k in range(2, self.T + 1):
            self.A[k] = self.AA[k] = self.D[k] = 0  # Обнуляем рабочие массивы
        self.A[1] = 0  # Базовое значение для расчетов
        self.AA[1] = 1  # Устанавливаем цель: 1 серия для начала
        self.D[1] = 1  # Помечаем ее как фиктивную (пока данных нет)
        self.L = 1  # Начинаем с 1-го уровня

        # Переменные управления циклами распределения:
        i, j, k, m = self.T - 2, 1, 1, 1
        run_ptr = 0  # Указатель на текущую реальную серию из входных данных
        total = len(self.initial_runs)

        print("ФАЗА РАСПРЕДЕЛЕНИЯ")
        while run_ptr < total:
            # ШАГ C5: Запись реальной серии
            phys = self.TAPE_idx[k]  # Определяем, на какую физическую ленту писать
            self.tapes[phys].append(self.initial_runs[run_ptr])  # 'Записываем' данные
            self.D[k] -= 1  # Уменьшаем счетчик фиктивных серий (заменили пустоту реальностью)
            print(f"Записана серия {self.initial_runs[run_ptr]} на ленту {k} (физ.{phys})")
            run_ptr += 1  # Переходим к следующей входной серии

            # ШАГ C6: Проверка завершения подуровня/шага
            m -= 1  # Уменьшаем счетчик записей в текущем блоке
            if m > 0: continue  # Если в блоке еще есть место, пишем дальше
            k -= 1  # Если блок заполнен, переходим к следующей ленте
            if k > 0:
                # Вычисляем количество серий для записи на следующую ленту
                m = self.AA[self.T - j] - self.AA[self.T - j + 1]
                continue

            # ШАГ C4: Завершение шага (i, j)
            j -= 1
            if j > 0:
                k = j
                m = self.A[self.T - j - 1]  # Установка параметров для нового цикла слияния
            else:
                # ШАГ C3: Завершение подуровня i
                i += 1
                if i < self.T - 1:
                    j = i
                    k = j
                    m = self.A[self.T - j - 1]
                else:
                    # ШАГ C2: Переход на новый математический уровень
                    self.L += 1
                    for idx in range(1, self.T + 1): self.A[idx] = self.AA[idx]  # Запоминаем старые цели
                    for idx in range(1, self.T):
                        # Ключевая формула: новое целевое распределение через сумму предыдущих
                        self.AA[self.T - idx] = self.AA[self.T - idx + 1] + self.A[idx]

                    # Циклическая перестановка физических лент (чтобы не перематывать их)
                    last_phys = self.TAPE_idx[self.T - 1]
                    for idx in range(self.T - 1, 1, -1): self.TAPE_idx[idx] = self.TAPE_idx[idx - 1]
                    self.TAPE_idx[1] = last_phys

                    # Заполняем счетчики фиктивных серий согласно новым целям AA
                    for idx in range(1, self.T): self.D[idx] = self.AA[idx + 1]
                    i = 1
                    j = i
                    k = j
                    m = self.A[self.T - j - 1]

        self.log_state("РАСПРЕДЕЛЕНИЕ ЗАВЕРШЕНО")

        print("\nФАЗА СЛИЯНИЯ")
        # ШАГ C7: Подготовка к слиянию
        for idx in range(1, self.T):
            self.M[idx] = self.AA[idx + 1]  # Установка порога для контроля фиктивных серий

        while self.L > 0:
            print(f"\nКаскад уровня {self.L}")
            # ШАГ C8: Каскадное слияние (от T-1-путевого до 1-путевого)
            for p in range(self.T - 1, 0, -1):
                out_phys = self.TAPE_idx[p + 1]  # Лента-приемник для текущего прохода
                while True:
                    # Условие выхода: лента p пуста (и нет фиктивных серий для обработки)
                    if not self.tapes[self.TAPE_idx[p]] and self.D[p] <= self.M[p]:
                        break

                    src_runs = []  # Список серий, которые будем сливать вместе
                    for s in range(1, p + 1):
                        # Если на ленте-источнике есть фиктивная серия:
                        if self.D[s] > self.M[p]:
                            self.D[s] -= 1  # Мы ее "тратим", не трогая реальные данные
                        # Если фиктивных нет, берем реальные данные:
                        elif self.tapes[self.TAPE_idx[s]]:
                            src_runs.append(self.tapes[self.TAPE_idx[s]].pop(0))

                    if src_runs:
                        # Реальное слияние данных с помощью кучи (heap)
                        merged = list(heapq.merge(*src_runs))
                        self.tapes[out_phys].append(merged)  # Записываем результат на выходную ленту
                        print(f"  Слияние {len(src_runs)} серий -> на физ.ленту {out_phys}: {merged}")
                    else:
                        # Если все источники дали фиктивные серии, выход тоже получает фиктивную
                        self.D[p + 1] += 1
                        print(f"  Слияние фиктивных серий -> лента {p + 1}")

                # Уменьшаем порог M для следующего порядка слияния в каскаде
                for idx in range(1, p): self.M[idx] -= self.M[p]

            # ШАГ C9: Опускание на уровень ниже
            self.L -= 1
            # Циклическая перестановка лент (сдвиг ролей)
            last = self.TAPE_idx.pop()
            self.TAPE_idx.insert(1, last)
            # Обнуление служебных переменных перед новым уровнем слияния
            for idx in range(1, self.T + 1): self.D[idx] = 0; self.M[idx] = 0
            self.log_state("СОСТОЯНИЕ ПОСЛЕ СПУСКА")

        # ЗАВЕРШЕНИЕ
        all_final = []
        for t in self.tapes:
            all_final.extend(t)

        if len(all_final) > 1:
            return list(heapq.merge(*all_final))
        return all_final[0] if all_final else []


if __name__ == "__main__":
    data = [15,1, 2, 45, 10, 7, 22, 1, 60, 3, 11]
    sorter = KnuthCascadeSorter(data, num_tapes=4)
    result = sorter.run()
    print(f"\nИТОГОВЫЙ СПИСОК: {result}")