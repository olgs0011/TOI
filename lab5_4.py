import math
import random


def get_primes(b):
    """Решето Эратосфена для получения простых чисел до B."""
    primes = []
    sieve = [True] * (b + 1)
    for p in range(2, b + 1):
        if sieve[p]:
            primes.append(p)
            for i in range(p * p, b + 1, p):
                sieve[i] = False
    return primes


def get_all_factors(n):
    """Простая функция для поиска всех делителей числа."""
    factors = []
    d = 2
    temp = n
    if temp == 0: return [0]
    if temp == 1: return [1]
    while d * d <= temp:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    if temp > 1:
        factors.append(temp)
    return factors


def pollard_p_minus_1(n, b_bound):
    print(f"АЛГОРИТМ 6.4")
    print(f"Входные данные: N = {n}, Начальное B = {b_bound}")

    # Формируем T
    primes = get_primes(b_bound)
    t_exponent = 1
    print(f"\nПОДГОТОВКА Формируем экспоненту T из простых чисел до B={b_bound}:")
    for q in primes:
        r = int(math.log(n, q))
        t_exponent *= (q ** r)
    print(f"Вычисленное значение T (произведение q^r): {t_exponent}")

    iteration = 1
    while True:
        print(f"\nИТЕРАЦИЯ {iteration}")
        a = random.randint(2, n - 2)
        print(f"1. Выбрано случайное a = {a}")

        # Проверка НОД(a, N)
        d = math.gcd(a, n)
        if 1 < d < n:
            print(f" Повезло! НОД(a, N) сразу дал нетривиальный делитель: {d}")
            return d

        print(f"2. Вычисляем b = a^T - 1 (mod N)...")
        a_pow_t = pow(a, t_exponent, n)
        b = (a_pow_t - 1) % n
        print(f"   a^T mod N = {a_pow_t}")
        print(f"   b = {b}")

        # РАЗЛОЖЕНИЕ b НА МНОЖИТЕЛИ
        b_factors = get_all_factors(b)
        n_factors_hidden = get_all_factors(n)  # Мы "как бы" их не знаем, но для лога покажем
        print(f"   АНАЛИЗ Разложение b на простые множители: {b_factors}")

        # Шаг 2: НОД
        n1 = math.gcd(b, n)
        print(f"3. Вычисляем N1 = НОД(b, N) = НОД({b}, {n})")

        if 1 < n1 < n:
            print(f"\n   УСПЕХ Найден общий нетривиальный делитель: {n1}")
            print(f"   Заметим, что {n1} присутствует в разложении b: {n1 in b_factors}")
            return n1
        elif n1 == 1:
            print("   Результат N1 = 1. Число p-1 не B-гладкое. Увеличиваем B...")
            b_bound += 5
            return pollard_p_minus_1(n, b_bound)
        else:
            print("   Результат N1 = N. Все делители p-1 оказались B-гладкими. Смена 'a'...")
            iteration += 1


# Тест
n_test = 67*107  # 43 * 47
pollard_p_minus_1(n_test, 10)