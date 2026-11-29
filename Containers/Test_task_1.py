

# # Пытаемся импортировать scipy для точных табличных функций
# try:
#     from scipy.stats import norm
#     HAS_SCIPY = True
# except ImportError:
#     HAS_SCIPY = False
#     print("Внимание: scipy не найден. Функции Лапласа/Гаусса считаются через math.erf.\n")

# # ==========================================
# # 1. Число сочетаний C(n, k)
# # ==========================================
# def combinations(n, k):
#     if k < 0 or k > n: return 0
#     return math.comb(n, k)
# print( combinations(8,2) * combinations(6,2), combinations(7,2) * combinations(7,2),  combinations(6,2) * combinations(8,2))

print(0.0907 + 0.218 + 0.261 + 0.209)
# # ==========================================
# # 2. Формула Бернулли
# # ==========================================
# def bernoulli(n, k, p):
#     q = 1 - p
#     return combinations(n, k) * (p ** k) * (q ** (n - k))

# # ==========================================
# # 3. Формула Пуассона
# # ==========================================
# def poisson(n, k, p):
#     lam = n * p
#     return (lam ** k) * math.exp(-lam) / math.factorial(k)

# # ==========================================
# # 4. Формула Байеса и Полной вероятности
# # ==========================================
# def full_probability(priors, conditionals):
#     return sum(p_h * p_a_h for p_h, p_a_h in zip(priors, conditionals))

# def bayes(prior, conditional, total_prob):
#     if total_prob == 0: return 0
#     return (prior * conditional) / total_prob

# # ==========================================
# # 5. Функция Гаусса (Плотность вероятности)
# # ==========================================
# def gauss_density(x):
#     """Локальная функция Муавра-Лапласа (phi(x))"""
#     return (1 / math.sqrt(2 * math.pi)) * math.exp(-(x ** 2) / 2)

# # ==========================================
# # 6. Функция Лапласа (Интеграл вероятности)
# # ==========================================
# def laplace_integral(x):
#     """Интегральная функция Лапласа (Phi(x)), значения от -0.5 до 0.5"""
#     if HAS_SCIPY:
#         return norm.cdf(x) - 0.5
#     else:
#         return 0.5 * math.erf(x / math.sqrt(2))

# # ==========================================
# # 7. Теоремы Муавра-Лапласа
# # ==========================================
# def local_laplace(n, k, p):
#     """Локальная теорема (вероятность ровно k раз)"""
#     q = 1 - p
#     np_val = n * p
#     sqrt_npq = math.sqrt(n * p * q)
#     x = (k - np_val) / sqrt_npq
#     # Возвращаем значение по формуле: (1 / sqrt(npq)) * phi(x)
#     return (1 / sqrt_npq) * gauss_density(x)

# def integral_laplace(n, k1, k2, p):
#     """Интегральная теорема (вероятность от k1 до k2 раз)"""
#     q = 1 - p
#     np_val = n * p
#     sqrt_npq = math.sqrt(n * p * q)
    
#     x1 = (k1 - np_val) / sqrt_npq
#     x2 = (k2 - np_val) / sqrt_npq
    
#     # Формула: Phi(x2) - Phi(x1)
#     return laplace_integral(x2) - laplace_integral(x1)


# # ==========================================
# # ТЕСТИРОВАНИЕ НА ЗАДАЧАХ ИЗ ВАШИХ ВАРИАНТОВ
# # ==========================================
# if __name__ == "__main__":
#     print("=== ТЕСТЫ ПО ЗАДАЧАМ ИЗ ВАРИАНТОВ ===\n")

#     # --- Задача 4 (Вариант 12, Байес и Полная вероятность) ---
#     print("--- Задача 4 (Вариант 12): Фирмы ---")
#     priors = [2/6, 1/6, 3/6] # P(H1), P(H2), P(H3)
#     conds = [0.8, 0.9, 0.7]   # P(A|H1), P(A|H2), P(A|H3)
    
#     p_A = full_probability(priors, conds)
#     print(f"Полная вероятность P(A): {p_A:.4f}")
    
#     for i in range(3):
#         p_h_a = bayes(priors[i], conds[i], p_A)
#         print(f"  P(H{i+1}|A): {p_h_a:.4f}")

#     # --- Задача 5 (Вариант 13, Пуассон) ---
#     print("\n--- Задача 5 (Вариант 13): Завод и брак ---")
#     n = 12000
#     p = 0.0005
#     print(f"P(0): {poisson(n, 0, p):.5f}")
#     print(f"P(1): {poisson(n, 1, p):.5f}")
#     print(f"P(2): {poisson(n, 2, p):.5f}")
#     print(f"P(3): {poisson(n, 3, p):.5f}")

#     # --- Задача 6 (Вариант 13, Интегральный Муавр-Лаплас) ---
#     print("\n--- Задача 6 (Вариант 13): Семена ---")
#     n = 500
#     p = 0.8
#     # Пункт а: менее 390
#     print(f"P(k < 390)  [от 0 до 390]: {integral_laplace(n, 0, 390, p):.4f}")
#     # Пункт б: от 390 до 410
#     print(f"P(390<k<410)[от 390 до 410]: {integral_laplace(n, 390, 410, p):.4f}")
    
#     # Локальная теорема (пример: ровно 400 из 500)
#     print(f"P(k = 400)  [локальная]: {local_laplace(n, 400, p):.4f}")

#     # --- Задача 3 (Вариант 12, Бернулли) ---
#     print("\n--- Задача 3 (Вариант 12): Ученики ---")
#     n = 10
#     k = 4
#     p = 0.2 # Вероятность неготовности
#     print(f"P(ровно 4 неготовых из 10): {bernoulli(n, k, p):.4f}")
