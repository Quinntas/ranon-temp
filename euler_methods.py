import math  # Importa a biblioteca math para funções matemáticas (exp, log, etc.)


# Função auxiliar para formatar números float para string
def formatar_numero(num, decimais=8):
    """Formata número com um número específico de casas decimais."""
    # Retorna o número formatado como string com a precisão definida
    return f"{num:.{decimais}f}"


# Implementação do Método do Ponto Médio (Runge-Kutta de ordem 2)
def metodo_ponto_medio(f, a, b, N, alpha, sol_exata=None, mostrar_passos=False):
    """
    Método do Ponto Médio para resolver o PVI: y' = f(t, y).
    Fórmula: w_{i+1} = w_i + h * f(t_i + h/2, w_i + (h/2)*f(t_i, w_i))

    Args:
        f: A função f(t, y) da equação diferencial.
        a: Início do intervalo de tempo.
        b: Fim do intervalo de tempo.
        N: Número total de passos (subintervalos).
        alpha: Condição inicial y(a) = alpha.
        sol_exata: Função da solução exata y(t) para comparação (opcional).
        mostrar_passos: Se True, imprime uma tabela com os resultados passo a passo.
    """
    # Calcula o tamanho do passo h (comprimento do intervalo / número de passos)
    h = (b - a) / N
    # Inicializa a variável independente t com o valor inicial a
    t = a
    # Inicializa a variável dependente w com a condição inicial alpha
    w = alpha
    # Cria uma lista para armazenar os resultados, começando com o ponto inicial
    resultados = [(t, w)]

    # Verifica se deve imprimir o cabeçalho da tabela
    if mostrar_passos:
        # Imprime informações sobre o método e parâmetros
        print(f"Método do Ponto Médio: Intervalo [{a}, {b}], N = {N}, h = {h}")
        # Imprime a condição inicial
        print(f"Condição inicial: y({a}) = {alpha}")
        # Imprime uma linha separadora
        print("-" * 100)
        # Define o cabeçalho das colunas da tabela
        cabecalho = f"{'i':<5} {'t':<10} {'w (aprox)':<15}"
        # Se a solução exata for fornecida, adiciona colunas de comparação
        if sol_exata:
            cabecalho += f" {'y (exato)':<15} {'Erro Abs':<15}"
        # Imprime o cabeçalho
        print(cabecalho)

        # Prepara a linha de dados para o passo 0 (condição inicial)
        linha = f"{0:<5} {formatar_numero(t, 6):<10} {formatar_numero(w, 8):<15}"
        # Se houver solução exata, calcula e adiciona o erro
        if sol_exata:
            # Calcula o valor exato em t
            y_real = sol_exata(t)
            # Calcula o erro absoluto |aproximação - exato|
            erro = abs(w - y_real)
            # Adiciona os valores formatados à linha
            linha += f" {formatar_numero(y_real, 8):<15} {formatar_numero(erro, 8):<15}"
        # Imprime a linha do passo 0
        print(linha)

    # Loop principal para calcular os passos de 1 até N
    for i in range(1, N + 1):
        # --- Cálculo do passo do Ponto Médio ---
        # A fórmula é: w = w + h * f(t + h/2, w + (h/2) * f(t, w))

        # Calcula o tempo no meio do intervalo (t + h/2)
        t_meio_passo = t + h / 2
        # Prediz o valor de w no meio do intervalo usando Euler simples
        w_meio_passo = w + (h / 2) * f(t, w)

        # Atualiza w usando a inclinação calculada no ponto médio
        w = w + h * f(t_meio_passo, w_meio_passo)
        # Atualiza t para o próximo ponto da malha
        t = a + i * h

        # Armazena o par (t, w) na lista de resultados
        resultados.append((t, w))

        # Se solicitado, imprime os dados do passo atual
        if mostrar_passos:
            # Formata os dados básicos (iteração, t, w)
            linha = f"{i:<5} {formatar_numero(t, 6):<10} {formatar_numero(w, 8):<15}"
            # Se houver solução exata, calcula e formata o erro
            if sol_exata:
                y_real = sol_exata(t)
                erro = abs(w - y_real)
                linha += (
                    f" {formatar_numero(y_real, 8):<15} {formatar_numero(erro, 8):<15}"
                )
            # Imprime a linha
            print(linha)

    # Se mostrou passos, imprime uma linha final para fechar a tabela
    if mostrar_passos:
        print("-" * 100)

    # Retorna a lista completa de resultados
    return resultados


# Implementação do Método de Euler Modificado (Heun)
def metodo_euler_modificado(f, a, b, N, alpha, sol_exata=None, mostrar_passos=False):
    """
    Método de Euler Modificado para resolver o PVI: y' = f(t, y).
    Fórmula: w_{i+1} = w_i + (h/2) * [f(t_i, w_i) + f(t_{i+1}, w_i + h*f(t_i, w_i))]

    Args:
        f: A função f(t, y).
        a: Início do intervalo.
        b: Fim do intervalo.
        N: Número de passos.
        alpha: Condição inicial y(a).
        sol_exata: Função da solução exata (opcional).
        mostrar_passos: Mostrar passo a passo.
    """
    # Calcula o tamanho do passo h
    h = (b - a) / N
    # Inicializa t com o valor inicial a
    t = a
    # Inicializa w com a condição inicial alpha
    w = alpha
    # Lista para armazenar resultados
    resultados = [(t, w)]

    # Configuração da visualização da tabela (cabeçalho)
    if mostrar_passos:
        print(f"Método de Euler Modificado: Intervalo [{a}, {b}], N = {N}, h = {h}")
        print(f"Condição inicial: y({a}) = {alpha}")
        print("-" * 100)
        cabecalho = f"{'i':<5} {'t':<10} {'w (aprox)':<15}"
        if sol_exata:
            cabecalho += f" {'y (exato)':<15} {'Erro Abs':<15}"
        print(cabecalho)

        # Linha inicial (passo 0)
        linha = f"{0:<5} {formatar_numero(t, 6):<10} {formatar_numero(w, 8):<15}"
        if sol_exata:
            y_real = sol_exata(t)
            erro = abs(w - y_real)
            linha += f" {formatar_numero(y_real, 8):<15} {formatar_numero(erro, 8):<15}"
        print(linha)

    # Loop principal para os passos de 1 a N
    for i in range(1, N + 1):
        # --- Cálculo do passo de Euler Modificado ---

        # Armazena o tempo atual (t_i)
        t_atual = t
        # Calcula o próximo tempo (t_{i+1})
        t_proximo = a + i * h

        # 1. Predição: Estima w_{i+1} usando Euler simples
        # euler_pred = w_i + h * f(t_i, w_i)
        predicao_euler = w + h * f(t_atual, w)

        # 2. Correção: Calcula w_{i+1} usando a média das inclinações
        # Inclinação no início: f(t_i, w_i)
        # Inclinação no fim (estimada): f(t_{i+1}, predicao_euler)
        w = w + (h / 2) * (f(t_atual, w) + f(t_proximo, predicao_euler))

        # Atualiza t para o próximo passo
        t = t_proximo

        # Salva o resultado
        resultados.append((t, w))

        # Imprime os dados se solicitado
        if mostrar_passos:
            linha = f"{i:<5} {formatar_numero(t, 6):<10} {formatar_numero(w, 8):<15}"
            if sol_exata:
                y_real = sol_exata(t)
                erro = abs(w - y_real)
                linha += (
                    f" {formatar_numero(y_real, 8):<15} {formatar_numero(erro, 8):<15}"
                )
            print(linha)

    # Linha final da tabela
    if mostrar_passos:
        print("-" * 100)

    # Retorna resultados
    return resultados


# Bloco principal de execução
if __name__ == "__main__":
    # --- Exercício 1a ---
    # Imprime separador e enunciado
    print("\n" + "=" * 80)
    print("Exercício 1a)")
    print("y' = t*e^(3t) - 2y, 0 <= t <= 1, y(0) = 0, h = 0.5")

    # Define a função f(t, y) para o exercício 1a
    def f_a(t, y):
        # Retorna t * e^(3t) - 2y
        return t * math.exp(3 * t) - 2 * y

    # Define a solução exata para comparação
    def exata_a(t):
        # Solução analítica dada: (1/5)te^(3t) - (1/25)e^(3t) + (1/25)e^(-2t)
        return (
            (1 / 5) * t * math.exp(3 * t)
            - (1 / 25) * math.exp(3 * t)
            + (1 / 25) * math.exp(-2 * t)
        )

    # Define os parâmetros do problema
    a, b, alpha, h = 0, 1, 0, 0.5
    # Calcula o número de passos N arredondando para garantir que seja inteiro
    N = int(round((b - a) / h))

    # Executa o Método do Ponto Médio
    print("\n>>> Método do Ponto Médio")
    metodo_ponto_medio(f_a, a, b, N, alpha, sol_exata=exata_a, mostrar_passos=True)

    # Executa o Método de Euler Modificado
    print("\n>>> Método de Euler Modificado")
    metodo_euler_modificado(f_a, a, b, N, alpha, sol_exata=exata_a, mostrar_passos=True)

    # --- Exercício 1b ---
    # Imprime separador e enunciado
    print("\n" + "=" * 80)
    print("Exercício 1b)")
    print("y' = 1 + (t - y)^2, 2 <= t <= 3, y(2) = 1, h = 0.5")

    # Define a função f(t, y) para o exercício 1b
    def f_b(t, y):
        # Retorna 1 + (t - y)^2
        return 1 + (t - y) ** 2

    # Define a solução exata para comparação
    def exata_b(t):
        # Solução exata: y(t) = t + 1 / (1 - t)
        return t + 1 / (1 - t)

    # Define os parâmetros do problema
    a, b, alpha, h = 2, 3, 1, 0.5
    # Calcula N
    N = int(round((b - a) / h))

    # Executa o Método do Ponto Médio
    print("\n>>> Método do Ponto Médio")
    metodo_ponto_medio(f_b, a, b, N, alpha, sol_exata=exata_b, mostrar_passos=True)

    # Executa o Método de Euler Modificado
    print("\n>>> Método de Euler Modificado")
    metodo_euler_modificado(f_b, a, b, N, alpha, sol_exata=exata_b, mostrar_passos=True)

    # --- Exercício 1c ---
    # Imprime separador e enunciado
    print("\n" + "=" * 80)
    print("Exercício 1c)")
    print("y' = 1 + y/t, 1 <= t <= 2, y(1) = 2, h = 0.25")

    # Define a função f(t, y) para o exercício 1c
    def f_c(t, y):
        # Retorna 1 + y / t
        return 1 + y / t

    # Define a solução exata para comparação
    def exata_c(t):
        # Solução exata: t * ln(t) + 2t
        return t * math.log(t) + 2 * t

    # Define os parâmetros do problema
    a, b, alpha, h = 1, 2, 2, 0.25
    # Calcula N
    N = int(round((b - a) / h))

    # Executa o Método do Ponto Médio
    print("\n>>> Método do Ponto Médio")
    metodo_ponto_medio(f_c, a, b, N, alpha, sol_exata=exata_c, mostrar_passos=True)

    # Executa o Método de Euler Modificado
    print("\n>>> Método de Euler Modificado")
    metodo_euler_modificado(f_c, a, b, N, alpha, sol_exata=exata_c, mostrar_passos=True)
