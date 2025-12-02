import math


def format_number(num, decimals=8):
    """Formatar número com 8 casas decimais sem notação científica"""
    return f"{num:.{decimals}f}"


def runge_kutta_system_detailed(f_list, a, b, N, initial_conditions, show_steps=True):
    """
    Método de Runge-Kutta de quarta ordem para sistemas de EDOs

    Parâmetros:
    f_list: lista de funções [f1, f2, ..., fm] onde fi(t, u1, u2, ..., um)
    a, b: extremidades do intervalo
    N: número de subintervalos
    initial_conditions: lista [α1, α2, ..., αm] das condições iniciais
    """
    h = (b - a) / N
    m = len(f_list)  # número de equações no sistema
    t = a
    w = initial_conditions.copy()

    if show_steps:
        print(f"h = (b - a)/N = ({b} - {a})/{N} = {format_number(h)}")
        print(f"t₀ = {format_number(a)}")
        for i in range(m):
            print(f"w{i + 1},₀ = {format_number(w[i])}")
        print()

    results = [(t, w.copy())]

    for j in range(1, N + 1):
        if show_steps:
            print(f"ITERAÇÃO {j}:")
            print(f"t{j - 1} = {format_number(t)}")
            for i in range(m):
                print(f"w{i + 1},{j - 1} = {format_number(w[i])}")
            print()

        # Calcular k1,i para i = 1, 2, ..., m
        k1 = []
        for i in range(m):
            k1_i = h * f_list[i](t, *w)
            k1.append(k1_i)
            if show_steps:
                print(
                    f"k₁,{i + 1} = h × f{i + 1}(t{j - 1}, w₁,{j - 1}, w₂,{j - 1}, ...) = {format_number(h)} × f{i + 1}({format_number(t)}, {', '.join([format_number(wi) for wi in w])})")
                print(f"     = {format_number(h)} × {format_number(f_list[i](t, *w))} = {format_number(k1_i)}")

        if show_steps:
            print()

        # Calcular k2,i para i = 1, 2, ..., m
        k2 = []
        w_temp = [w[i] + k1[i] / 2 for i in range(m)]
        for i in range(m):
            k2_i = h * f_list[i](t + h / 2, *w_temp)
            k2.append(k2_i)
            if show_steps:
                print(f"k₂,{i + 1} = h × f{i + 1}(t{j - 1} + h/2, w₁,{j - 1} + k₁,₁/2, w₂,{j - 1} + k₁,₂/2, ...)")
                print(
                    f"     = {format_number(h)} × f{i + 1}({format_number(t + h / 2)}, {', '.join([format_number(wi) for wi in w_temp])})")
                print(
                    f"     = {format_number(h)} × {format_number(f_list[i](t + h / 2, *w_temp))} = {format_number(k2_i)}")

        if show_steps:
            print()

        # Calcular k3,i para i = 1, 2, ..., m
        k3 = []
        w_temp = [w[i] + k2[i] / 2 for i in range(m)]
        for i in range(m):
            k3_i = h * f_list[i](t + h / 2, *w_temp)
            k3.append(k3_i)
            if show_steps:
                print(f"k₃,{i + 1} = h × f{i + 1}(t{j - 1} + h/2, w₁,{j - 1} + k₂,₁/2, w₂,{j - 1} + k₂,₂/2, ...)")
                print(
                    f"     = {format_number(h)} × f{i + 1}({format_number(t + h / 2)}, {', '.join([format_number(wi) for wi in w_temp])})")
                print(
                    f"     = {format_number(h)} × {format_number(f_list[i](t + h / 2, *w_temp))} = {format_number(k3_i)}")

        if show_steps:
            print()

        # Calcular k4,i para i = 1, 2, ..., m
        k4 = []
        w_temp = [w[i] + k3[i] for i in range(m)]
        for i in range(m):
            k4_i = h * f_list[i](t + h, *w_temp)
            k4.append(k4_i)
            if show_steps:
                print(f"k₄,{i + 1} = h × f{i + 1}(t{j - 1} + h, w₁,{j - 1} + k₃,₁, w₂,{j - 1} + k₃,₂, ...)")
                print(
                    f"     = {format_number(h)} × f{i + 1}({format_number(t + h)}, {', '.join([format_number(wi) for wi in w_temp])})")
                print(f"     = {format_number(h)} × {format_number(f_list[i](t + h, *w_temp))} = {format_number(k4_i)}")

        if show_steps:
            print()

        # Calcular wi,j+1 para i = 1, 2, ..., m
        for i in range(m):
            w_new = w[i] + (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) / 6
            if show_steps:
                print(f"w{i + 1},{j} = w{i + 1},{j - 1} + (k₁,{i + 1} + 2k₂,{i + 1} + 2k₃,{i + 1} + k₄,{i + 1})/6")
                print(
                    f"      = {format_number(w[i])} + ({format_number(k1[i])} + 2×{format_number(k2[i])} + 2×{format_number(k3[i])} + {format_number(k4[i])})/6")
                print(
                    f"      = {format_number(w[i])} + {format_number((k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) / 6)} = {format_number(w_new)}")
            w[i] = w_new

        t = a + j * h
        if show_steps:
            print(f"t{j} = a + {j}h = {format_number(a)} + {j}×{format_number(h)} = {format_number(t)}")
            print()
            print("-" * 80)
            print()

        results.append((t, w.copy()))

    return results


# EXEMPLO 1: Sistema de equações diferenciais de primeira ordem
print("=" * 100)
print("EXEMPLO 1: Sistema de equações diferenciais de primeira ordem")
print("=" * 100)
print("Sistema:")
print("u' = 3u + 2v - (2t² + 1)e^(2t)")
print("v' = 4u + v + (t² + 2t - 4)e^(2t)")
print("Condições iniciais: u(0) = 1, v(0) = 1")
print("Intervalo: 0 ≤ t ≤ 1")
print("h = 0.2")
print()


def f1_ex1(t, u, v):
    return 3 * u + 2 * v - (2 * t ** 2 + 1) * math.exp(2 * t)


def f2_ex1(t, u, v):
    return 4 * u + v + (t ** 2 + 2 * t - 4) * math.exp(2 * t)


f_list_ex1 = [f1_ex1, f2_ex1]
results_ex1 = runge_kutta_system_detailed(f_list_ex1, 0, 1, 5, [1, 1], show_steps=True)

print("TABELA DE RESULTADOS:")
print("-" * 60)
print(f"{'j':>3} {'t':>12} {'u (w1,j)':>16} {'v (w2,j)':>16}")
print("-" * 60)
for j, (t, w) in enumerate(results_ex1):
    print(f"{j:>3} {format_number(t):>12} {format_number(w[0]):>16} {format_number(w[1]):>16}")

print("\n" + "=" * 100 + "\n")

# EXEMPLO 2: Equação diferencial de segunda ordem convertida em sistema
print("EXEMPLO 2: Equação diferencial de segunda ordem")
print("=" * 100)
print("Equação original: y'' - 2y' + y = te^t - t")
print("Condições iniciais: y(0) = 0, y'(0) = 0")
print("Intervalo: 0 ≤ t ≤ 1")
print("h = 0.1")
print("Solução real: y(t) = (1/6)t³e^t - te^t + 2e^t - t - 2")
print()

print("TRANSFORMAÇÃO EM SISTEMA:")
print("Fazendo u = y e v = y', temos:")
print("u' = v")
print("v' = y'' = 2y' - y + te^t - t = 2v - u + te^t - t")
print("Condições iniciais: u(0) = 0, v(0) = 0")
print()


def f1_ex2(t, u, v):
    return v


def f2_ex2(t, u, v):
    return 2 * v - u + t * math.exp(t) - t


def exact_solution_ex2(t):
    return (1 / 6) * t ** 3 * math.exp(t) - t * math.exp(t) + 2 * math.exp(t) - t - 2


f_list_ex2 = [f1_ex2, f2_ex2]
results_ex2 = runge_kutta_system_detailed(f_list_ex2, 0, 1, 10, [0, 0], show_steps=True)

print("TABELA DE RESULTADOS COM COMPARAÇÃO:")
print("-" * 80)
print(f"{'j':>3} {'t':>12} {'y (RK)':>16} {'y (Real)':>16} {'Erro':>16}")
print("-" * 80)
for j, (t, w) in enumerate(results_ex2):
    exact = exact_solution_ex2(t)
    error = abs(exact - w[0])
    print(
        f"{j:>3} {format_number(t):>12} {format_number(w[0]):>16} {format_number(exact):>16} {format_number(error):>16}")

print("\n" + "=" * 100)