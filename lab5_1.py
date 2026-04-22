import random


# Вспомогательные функции для работы с многочленами в F_p

def poly_strip(a):
    """Удаляет ведущие нули многочлена."""
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def poly_mod(a, b, p):
    """Остаток от деления многочлена a на b в поле F_p."""
    a = poly_strip(a[:])
    b = poly_strip(b[:])
    if len(b) == 1 and b[0] == 0:
        raise ZeroDivisionError()

    while len(a) >= len(b):
        # Коэффициент, на который умножаем b, чтобы обнулить старший член a
        inv_b = pow(b[-1], p - 2, p)  # Обратный элемент в F_p
        factor = (a[-1] * inv_b) % p
        degree_diff = len(a) - len(b)

        for i in range(len(b)):
            a[i + degree_diff] = (a[i + degree_diff] - factor * b[i]) % p
        a = poly_strip(a)
    return a


def poly_mul_mod(a, b, mod_poly, p):
    """Умножение многочленов a * b по модулю mod_poly в F_p."""
    res = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        for j, cb in enumerate(b):
            res[i + j] = (res[i + j] + ca * cb) % p
    return poly_mod(res, mod_poly, p)


def poly_pow_mod(poly, exp, mod_poly, p):
    """Возведение многочлена в степень по модулю (бинарное возведение)."""
    res = [1]
    base = poly_mod(poly, mod_poly, p)
    while exp > 0:
        if exp % 2 == 1:
            res = poly_mul_mod(res, base, mod_poly, p)
        base = poly_mul_mod(base, base, mod_poly, p)
        exp //= 2
    return res


def poly_gcd(a, b, p):
    a, b = poly_strip(a[:]), poly_strip(b[:])
    while len(b) > 1 or (len(b) == 1 and b[0] != 0):
        a, b = b, poly_mod(a, b, p)
    # Нормализация (делаем старший коэффициент равным 1)
    inv = pow(a[-1], p - 2, p)
    return [(c * inv) % p for c in a]


def poly_eval(poly, x, p):
    """Вычисление значения многочлена в точке x по схеме Горнера."""
    res = 0
    for coeff in reversed(poly):
        res = (res * x + coeff) % p
    return res


# Основной алгоритм

def find_random_root(h_poly, p):
    """
    Реализация Алгоритма 4.3.
    h_poly: список коэффициентов [a0, a1, ..., ar]
    p: нечетное простое число
    """
    print(f"Начало поиска корня для h(x) = {h_poly} mod {p}")
    current_h = poly_strip(h_poly[:])

    iteration = 1
    while True:
        print(f"\nИтерация {iteration}")
        deg_h = len(current_h) - 1

        # Шаг 1: Выбрать случайное c
        c = random.randint(0, p - 1)
        val_at_c = poly_eval(current_h, c, p)
        print(f"Шаг 1: Выбрано случайное c = {c}. h({c}) ≡ {val_at_c} (mod {p})")

        if val_at_c == 0:
            print(f"Удача! h(c) = 0. Корень найден: {c}")
            return c

        # Шаг 2: Вычислить d(x) = НОД(h(x), (x - c)^((p-1)/2) - 1)
        print(f"Шаг 2: Вычисляем d(x) = НОД(h(x), (x - {c})^({(p - 1) // 2}) - 1)")

        # (x - c) в виде списка коэффициентов: [-c, 1]
        base_poly = [(-c) % p, 1]
        exponent = (p - 1) // 2

        # Вычисляем (x - c)^exponent mod h(x)
        temp_poly = poly_pow_mod(base_poly, exponent, current_h, p)
        # Вычитаем 1:
        temp_poly[0] = (temp_poly[0] - 1) % p

        d_x = poly_gcd(current_h, temp_poly, p)
        deg_d = len(d_x) - 1
        print(f"      Получено d(x) = {d_x}, степень deg(d) = {deg_d}")

        # Шаг 3: Проверка степени
        if deg_d < 1 or deg_d == deg_h:
            print(f"Шаг 3: deg(d)={deg_d} не подходит (0 или deg(h)). Пробуем снова.")
            iteration += 1
            continue

        # Шаг 4: Если deg d = 1
        if deg_d == 1:
            # d(x) = x + a0 => корень = -a0
            root = (-d_x[0] * pow(d_x[1], p - 2, p)) % p
            print(f"Шаг 4: Степень d(x) равна 1. Корень извлечен: {root}")
            return root

        # Шаг 5: Определить f(x) = d(x) и вернуться к шагу 1
        print(f"Шаг 5: deg(d)={deg_d}. Сужаем поиск: теперь h(x) = d(x).")
        current_h = d_x
        iteration += 1


# Пример запуска
if __name__ == "__main__":
    # h(x) = (x - 2)(x - 5)(x - 10) = x^3 - 17x^2 + 80x - 100
    # Для p = 13: x^3 + 9x^2 + 2x + 4
    p_val = 7
    h_test = [6, -5, 1, 0]  # 4 + 2x + 9x^2 + x^3                h(x) = [4, -4, 1, 0]

    root = find_random_root(h_test, p_val)
    print(f"\nИТОГ: Найден корень {root}")