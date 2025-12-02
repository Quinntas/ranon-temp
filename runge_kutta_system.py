import math  # Importa o módulo de matemática para funções como exp, sin, etc.


def formatar_numero(num, decimais=8):
    """Formata número com um número específico de casas decimais."""
    return f"{num:.{decimais}f}"  # Retorna o número formatado como string com a precisão definida.


def runge_kutta_sistema(F, a, b, N, alpha, sols_exatas=None, mostrar_passos=False):
    """
    Método de Runge-Kutta de quarta ordem para sistemas de EDOs.
    u' = F(t, u)

    Args:
        F: Lista de funções [f1, f2, ..., fm]. Cada função aceita (t, u), onde u é uma lista.
        a: Extremidade esquerda do intervalo.
        b: Extremidade direita do intervalo.
        N: Número de passos (inteiro).
        alpha: Lista de condições iniciais [u1(a), u2(a), ..., um(a)].
        sols_exatas: Lista de funções das soluções exatas para comparação (opcional).
        mostrar_passos: Se True, mostra a tabela de resultados.

    Returns:
        Lista de tuplas (t, w) onde w é a lista de aproximações [w1, w2, ..., wm].
    """
    m = len(
        alpha
    )  # Determina o número de equações no sistema baseado nas condições iniciais.
    h = (b - a) / N  # Calcula o tamanho do passo h.
    t = a  # Define o tempo inicial.
    w = list(
        alpha
    )  # Cria uma cópia das condições iniciais para o vetor de aproximações w.

    resultados = [
        (t, w[:])
    ]  # Inicializa a lista de resultados, salvando o estado inicial (w[:] cria uma cópia).

    if mostrar_passos:  # Verifica se deve imprimir a tabela passo a passo.
        print(
            f"Método de Runge-Kutta para Sistemas: Intervalo [{a}, {b}], N = {N}, h = {h}"
        )  # Imprime informações do intervalo e passo.
        print(f"Condições iniciais: {w}")  # Imprime as condições iniciais.
        print("-" * 120)  # Imprime uma linha separadora longa.

        # Criação do cabeçalho da tabela
        header = f"{'t':<8}"  # Começa o cabeçalho com a coluna de tempo 't'.
        for j in range(
            m
        ):  # Loop para criar colunas para cada variável do sistema (u1, u2...).
            header += (
                f" {'u' + str(j + 1) + ' aprox':<15}"  # Adiciona coluna de aproximação.
            )

        if sols_exatas:  # Se houver soluções exatas para comparação.
            for j in range(
                m
            ):  # Loop para criar colunas de exato e erro para cada variável.
                header += f" {'u' + str(j + 1) + ' exato':<15} {'Erro ' + str(j + 1):<15}"  # Adiciona colunas de valor exato e erro.
        print(header)  # Imprime o cabeçalho completo.

        # Imprime estado inicial (linha t=0)
        line = f"{formatar_numero(t, 2):<8}"  # Formata o tempo inicial.
        for val in w:  # Loop pelos valores iniciais de w.
            line += f" {formatar_numero(val, 8):<15}"  # Adiciona cada valor inicial formatado à linha.

        if sols_exatas:  # Se houver soluções exatas.
            for j in range(m):  # Loop para calcular erro inicial de cada variável.
                valor_exato = sols_exatas[j](t)  # Calcula valor exato em t.
                erro = abs(w[j] - valor_exato)  # Calcula erro absoluto.
                line += f" {formatar_numero(valor_exato, 8):<15} {formatar_numero(erro, 8):<15}"  # Adiciona à linha.
        print(line)  # Imprime a primeira linha.

    for i in range(1, N + 1):  # Loop principal do método (iterações de 1 a N).
        # Passo 3: Cálculo dos coeficientes k para o sistema
        # Cálculo de k1
        k1 = []  # Lista para armazenar k1 de cada equação.
        for j in range(m):  # Loop por cada equação do sistema.
            k1.append(h * F[j](t, w))  # Calcula k1 = h * f(t, w).

        # Cálculo de k2
        # Argumentos necessários: t + h/2, w + k1/2
        w_k1 = [
            w[x] + k1[x] / 2 for x in range(m)
        ]  # Calcula o vetor intermediário w + k1/2.
        k2 = []  # Lista para armazenar k2 de cada equação.
        for j in range(m):  # Loop por cada equação.
            k2.append(
                h * F[j](t + h / 2, w_k1)
            )  # Calcula k2 usando o ponto médio estimado por k1.

        # Cálculo de k3
        # Argumentos necessários: t + h/2, w + k2/2
        w_k2 = [
            w[x] + k2[x] / 2 for x in range(m)
        ]  # Calcula o vetor intermediário w + k2/2.
        k3 = []  # Lista para armazenar k3 de cada equação.
        for j in range(m):  # Loop por cada equação.
            k3.append(
                h * F[j](t + h / 2, w_k2)
            )  # Calcula k3 usando o ponto médio estimado por k2.

        # Cálculo de k4
        # Argumentos necessários: t + h, w + k3
        w_k3 = [w[x] + k3[x] for x in range(m)]  # Calcula o vetor intermediário w + k3.
        k4 = []  # Lista para armazenar k4 de cada equação.
        for j in range(m):  # Loop por cada equação.
            k4.append(
                h * F[j](t + h, w_k3)
            )  # Calcula k4 usando o final do intervalo estimado por k3.

        # Passo 4: Atualização de w (vetor solução)
        for j in range(m):  # Para cada variável do sistema.
            w[j] = (
                w[j] + (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j]) / 6
            )  # Média ponderada dos k's.

        t = a + i * h  # Atualiza o tempo t.
        resultados.append(
            (t, w[:])
        )  # Salva o resultado atual (w[:] cria cópia para não sobrescrever).

        if mostrar_passos:  # Se deve imprimir passo a passo.
            line = f"{formatar_numero(t, 2):<8}"  # Inicia linha com tempo t.
            for val in w:  # Adiciona valores aproximados de w.
                line += f" {formatar_numero(val, 8):<15}"  # Formata valor.

            if sols_exatas:  # Se houver solução exata.
                for j in range(m):  # Calcula exato e erro para cada variável.
                    valor_exato = sols_exatas[j](t)  # Valor exato.
                    erro = abs(w[j] - valor_exato)  # Erro absoluto.
                    line += f" {formatar_numero(valor_exato, 8):<15} {formatar_numero(erro, 8):<15}"  # Adiciona à linha.
            print(line)  # Imprime a linha da iteração.

    if mostrar_passos:  # Se mostrou passos.
        print("-" * 120)  # Fecha a tabela com linha.

    return resultados  # Retorna lista completa de resultados.


if __name__ == "__main__":
    # --- Exercício 1 ---
    print("\n" + "=" * 60)  # Imprime separador.
    print("Exercício 1)")  # Título do exercício.
    print("Sistema:")  # Descrição.
    print("u' = 3u + 2v - (2t^2 + 1)e^(2t), u(0) = 1")  # Equação 1.
    print("v' = 4u + v + (t^2 + 2t - 4)e^(2t), v(0) = 1")  # Equação 2.
    print("0 <= t <= 1, h = 0.2")  # Parâmetros.

    def f1_ex1(t, u):
        # u[0] representa u, u[1] representa v
        return 3 * u[0] + 2 * u[1] - (2 * t**2 + 1) * math.exp(2 * t)  # Define f1.

    def f2_ex1(t, u):
        # u[0] representa u, u[1] representa v
        return 4 * u[0] + u[1] + (t**2 + 2 * t - 4) * math.exp(2 * t)  # Define f2.

    # Soluções Exatas (Derivadas de Burden & Faires ou similar)
    def exata_u_ex1(t):
        return (
            (1 / 3) * math.exp(5 * t) - (1 / 3) * math.exp(-t) + math.exp(2 * t)
        )  # Solução exata para u.

    def exata_v_ex1(t):
        return (
            (1 / 3) * math.exp(5 * t) + (2 / 3) * math.exp(-t) + t**2 * math.exp(2 * t)
        )  # Solução exata para v.

    F_ex1 = [f1_ex1, f2_ex1]  # Lista de funções do sistema.
    a, b = 0, 1  # Intervalo de tempo.
    h = 0.2  # Tamanho do passo.
    N = int(round((b - a) / h))  # Número de passos.
    alpha_ex1 = [1, 1]  # Condições iniciais [u(0), v(0)].
    sols_exatas_ex1 = [exata_u_ex1, exata_v_ex1]  # Lista de soluções exatas.

    runge_kutta_sistema(
        F_ex1, a, b, N, alpha_ex1, sols_exatas=sols_exatas_ex1, mostrar_passos=True
    )  # Executa o método.

    # --- Exercício 2 ---
    print("\n" + "=" * 60)  # Separador.
    print("Exercício 2)")  # Título.
    print("EDO de Ordem Superior:")  # Tipo de problema.
    print("y'' - 2y' + y = t*e^t - t, 0 <= t <= 1")  # Equação original.
    print("y(0) = 0, y'(0) = 0, h = 0.1")  # Condições iniciais.
    print("Transformação em sistema:")  # Explicação da redução de ordem.
    print("u1 = y, u2 = y'")  # Definição das variáveis.
    print("u1' = u2")  # Primeira equação do sistema.
    print("u2' = 2u2 - u1 + t*e^t - t")  # Segunda equação do sistema (isolando y'').

    def f1_ex2(t, u):
        # u[0] = u1 = y, u[1] = u2 = y'
        return u[1]  # Derivada de y é y' (u2).

    def f2_ex2(t, u):
        # y'' = 2y' - y + t*e^t - t
        return 2 * u[1] - u[0] + t * math.exp(t) - t  # Define a EDO original isolada.

    # Solução Exata
    # y(t) = (1/6)t^3 e^t - t e^t + 2e^t - t - 2
    def exata_y_ex2(t):
        return (
            (1 / 6) * t**3 * math.exp(t) - t * math.exp(t) + 2 * math.exp(t) - t - 2
        )  # Solução exata y(t).

    # Derivada da solução exata (y'(t)) para comparar com u2
    def exata_y_prime_ex2(t):
        # Cálculo da derivada de y(t) para validar u2.
        # y'(t) = d/dt [ (1/6)t^3 e^t - t e^t + 2e^t - t - 2 ]
        # Resulta na expressão abaixo após aplicar regras de derivação.
        return (
            (1 / 6) * t**3 * math.exp(t)
            + 0.5 * t**2 * math.exp(t)
            - t * math.exp(t)
            + math.exp(t)
            - 1
        )  # Solução exata y'(t).

    F_ex2 = [f1_ex2, f2_ex2]  # Lista de funções.
    a, b = 0, 1  # Intervalo.
    h = 0.1  # Passo.
    N = int(round((b - a) / h))  # Número de passos.
    alpha_ex2 = [0, 0]  # y(0)=0, y'(0)=0.
    sols_exatas_ex2 = [exata_y_ex2, exata_y_prime_ex2]  # Soluções exatas para y e y'.

    runge_kutta_sistema(
        F_ex2, a, b, N, alpha_ex2, sols_exatas=sols_exatas_ex2, mostrar_passos=True
    )  # Executa o método.
