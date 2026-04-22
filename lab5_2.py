import math
import cmath


def lucas_investigation(a, b, max_n=6):
    print(f"Инициализация параметров (Определение 6.1)")

    # 1. Проверка НОД(a, b) = 1
    gcd_ab = math.gcd(a, b)
    print(f"1. Коэффициенты: a = {a}, b = {b}")
    print(f"2. НОД({a}, {b}) = {gcd_ab}")
    if gcd_ab != 1:
        print("Внимание: НОД(a, b) != 1. Условия определения могут быть нарушены.")

    # 2. Дискриминант D
    D = a ** 2 - 4 * b
    print(f"3. Дискриминант D = a^2 - 4b = {a}^2 - 4*{b} = {D}")
    if D == 0:
        raise ValueError("Дискриминант не должен быть равен 0.")

    # 3. Корни альфа и бета
    # Используем cmath для работы с комплексными числами (на случай D < 0)
    sqrt_D = cmath.sqrt(D)
    alpha = (a + sqrt_D) / 2
    beta = (a - sqrt_D) / 2

    print(f"4. Корни характеристического уравнения:")
    print(f"   alpha = {alpha}")
    print(f"   beta  = {beta}")

    # Функции для вычисления U_n и V_n по явным формулам (6.9)
    def get_Un(n):
        if n == 0: return 0
        val = (alpha ** n - beta ** n) / (alpha - beta)
        return int(round(val.real))

    def get_Vn(n):
        val = alpha ** n + beta ** n
        return int(round(val.real))

    # Формируем списки значений
    U = [get_Un(n) for n in range(max_n * 2 + 1)]
    V = [get_Vn(n) for n in range(max_n * 2 + 1)]

    print(f"Формирование последовательностей (n=0..{max_n * 2})")
    print(f"U_n: {U}")
    print(f"V_n: {V}")

    print("Проверка свойств Леммы 6.3")

    # Свойство 1: Рекуррентные соотношения (6.10)
    print("\n1. Проверка рекуррентных соотношений (6.10):")
    n_test = 11
    check_U = a * U[n_test] - b * U[n_test - 1]
    check_V = a * V[n_test] - b * V[n_test - 1]
    print(
        f"   U_{n_test + 1} = a*U_{n_test} - b*U_{n_test - 1} => {a}*{U[n_test]} - {b}*{U[n_test - 1]} = {check_U} (Ожидалось {U[n_test + 1]})")
    print(
        f"   V_{n_test + 1} = a*V_{n_test} - b*V_{n_test - 1} => {a}*{V[n_test]} - {b}*{V[n_test - 1]} = {check_V} (Ожидалось {V[n_test + 1]})")

    # Свойство 2: Формулы удвоения (6.11)
    print("\n2. Проверка формул удвоения (6.11) для n=2:")
    n_double = 2
    lhs_U2n = U[2 * n_double]
    rhs_U2n = U[n_double] * V[n_double]
    print(f"   U_{2 * n_double} = U_{n_double} * V_{n_double} => {lhs_U2n} = {U[n_double]} * {V[n_double]} = {rhs_U2n}")

    lhs_V2n = V[2 * n_double]
    rhs_V2n = (V[n_double] ** 2 + D * U[n_double] ** 2) // 2
    print(
        f"   V_{2 * n_double} = 1/2 * (V_{n_double}^2 + D*U_{n_double}^2) => {lhs_V2n} = 1/2 * ({V[n_double]}^2 + {D}*{U[n_double]}^2) = {rhs_V2n}")

    # Свойство 3: Связь n и n+1 (6.12)
    print("\n3. Проверка связи n и n+1 (6.12) для n=1:")
    n_step = 1
    rhs_U_next = (V[n_step] + a * U[n_step]) // 2
    rhs_V_next = (a * V[n_step] + D * U[n_step]) // 2
    print(
        f"   U_{n_step + 1} = 1/2 * (V_{n_step} + a*U_{n_step}) => {U[n_step + 1]} = 1/2 * ({V[n_step]} + {a}*{U[n_step]}) = {rhs_U_next}")
    print(
        f"   V_{n_step + 1} = 1/2 * (a*V_{n_step} + D*U_{n_step}) => {V[n_step + 1]} = 1/2 * ({a}*{V[n_step]} + {D}*{U[n_step]}) = {rhs_V_next}")

    # Свойство 4: Сложение индексов (6.13)
    print("\n4. Проверка сложения (6.13) для k=2, l=3:")
    k, l = 2, 3
    rhs_U_sum = (U[k] * V[l] + U[l] * V[k]) // 2
    rhs_V_sum = (V[k] * V[l] + D * U[k] * U[l]) // 2
    print(
        f"   U_{k + l} = 1/2 * (U_{k}*V_{l} + U_{l}*V_{k}) => {U[k + l]} = 1/2 * ({U[k]}*{V[l]} + {U[l]}*{V[k]}) = {rhs_U_sum}")
    print(
        f"   V_{k + l} = 1/2 * (V_{k}*V_{l} + D*U_{k}*U_{l}) => {V[k + l]} = 1/2 * ({V[k]}*{V[l]} + {D}*{U[k]}*{U[l]}) = {rhs_V_sum}")

    # Свойство 5: Тождество 4*b^n = V_n^2 - D*U_n^2
    print("\n5. Проверка основного тождества:")
    n_id = 3
    lhs_id = 4 * (b ** n_id)
    rhs_id = V[n_id] ** 2 - D * U[n_id] ** 2
    print(f"   4*b^{n_id} = V_{n_id}^2 - D*U_{n_id}^2 => 4*{b}^{n_id} = {V[n_id]}^2 - {D}*{U[n_id]}^2")
    print(f"   {lhs_id} = {rhs_id}")

    # Свойство 6: Делимость
    print("\n6. Проверка делимости: если d|n, то U_d|U_n")
    d, n_div = 2, 4  # 2 делит 4
    if n_div % d == 0:
        res = U[n_div] % U[d] == 0
        print(f"   d={d}, n={n_div}. Проверяем U_{d} | U_{n_div} => {U[d]} | {U[n_div]}. Результат: {res}")


# Пример запуска с параметрами a=1, b=-1 (Числа Фибоначчи и Люка)
# f(x) = x^2 - x - 1
lucas_investigation(a=1, b=-1)