import math  # Importa a biblioteca math para usar funções matemáticas como exp, log, etc.


# Define uma função auxiliar para formatar números float para string
def formatar_numero(num, decimais=8):
    """Formata número com um número específico de casas decimais."""
    # Retorna o número formatado como string com a precisão definida
    return f"{num:.{decimais}f}"


# Define a função principal que implementa o Método do Ponto Médio
def metodo_ponto_medio(f, a, b, N, alpha, sol_exata=None, mostrar_passos=False):
    """
    Método do Ponto Médio para resolver o PVI: y' = f(t, y).
    Fórmula: w_{i+1} = w_i + h * f(t_i + h/2, w_i + (h/2)*f(t_i, w_i))

    Args:
        f: A função f(t, y) que define a equação diferencial.
        a: O início do intervalo de tempo.
        b: O fim do intervalo de tempo.
        N: O número de passos (subintervalos).
        alpha: A condição inicial y(a).
        sol_exata: A função da solução exata (opcional, para cálculo de erro).
        mostrar_passos: Se True, imprime a tabela passo a passo.

    Returns:
        Uma lista de tuplas (t, w) com os resultados.
    """
    # Calcula o tamanho do passo h dividindo o intervalo pelo número de passos
    h = (b - a) / N
    # Inicializa a variável independente t com o valor inicial a
    t = a
    # Inicializa a aproximação w com a condição inicial alpha
    w = alpha
    # Cria uma lista para armazenar os resultados, começando com o estado inicial
    resultados = [(t, w)]

    # Verifica se o usuário deseja ver a tabela de execução
    if mostrar_passos:
        # Imprime o cabeçalho com informações gerais do método e parâmetros
        print(f"Método do Ponto Médio: Intervalo [{a}, {b}], N = {N}, h = {h}")
        # Imprime a condição inicial fornecida
        print(f"Condição inicial: y({a}) = {alpha}")
        # Imprime uma linha separadora
        print("-" * 100)
        # Define os títulos das colunas da tabela
        cabecalho = f"{'i':<5} {'t':<10} {'w (aprox)':<15}"
        # Se a solução exata foi fornecida, adiciona colunas para o valor exato e o erro
        if sol_exata:
            cabecalho += f" {'y (exato)':<15} {'Erro Abs':<15}"
        # Imprime o cabeçalho da tabela
        print(cabecalho)

        # Prepara a linha de dados para o passo 0 (inicial)
        linha = f"{0:<5} {formatar_numero(t, 6):<10} {formatar_numero(w, 8):<15}"
        # Se houver solução exata
        if sol_exata:
            # Calcula o valor exato em t
            y_real = sol_exata(t)
            # Calcula o erro absoluto
            erro = abs(w - y_real)
            # Adiciona os valores à linha
            linha += f" {formatar_numero(y_real, 8):<15} {formatar_numero(erro, 8):<15}"
        # Imprime a linha inicial
        print(linha)

    # Inicia o loop para calcular os passos de 1 até N
    for i in range(1, N + 1):
        # --- Lógica do Ponto Médio ---
        # A fórmula é: w = w + h * f(t + h/2, w + (h/2) * f(t, w))

        # Calcula o tempo no meio do intervalo (t + h/2)
        # O 't' atual aqui ainda é o t_{i-1}
        t_meio_passo = t + h / 2

        # Calcula uma estimativa de w no meio do passo usando Euler (w + (h/2) * f(t, w))
        w_meio_passo = w + (h / 2) * f(t, w)

        # Atualiza o valor de w usando a inclinação calculada no ponto médio
        w = w + h * f(t_meio_passo, w_meio_passo)

        # Atualiza o tempo t para o final do passo atual (t_i = a + i*h)
        t = a + i * h

        # Adiciona o novo par (t, w) à lista de resultados
        resultados.append((t, w))

        # Se a opção de mostrar passos estiver ativa
        if mostrar_passos:
            # Formata os dados básicos da iteração
            linha = f"{i:<5} {formatar_numero(t, 6):<10} {formatar_numero(w, 8):<15}"
            # Se houver solução exata, calcula e adiciona o erro
            if sol_exata:
                y_real = sol_exata(t)
                erro = abs(w - y_real)
                linha += (
                    f" {formatar_numero(y_real, 8):<15} {formatar_numero(erro, 8):<15}"
                )
            # Imprime a linha da iteração
            print(linha)

    # Imprime uma linha final se a tabela foi mostrada
    if mostrar_passos:
        print("-" * 100)

    # Retorna a lista completa de resultados calculados
    return resultados


# Bloco principal: executa apenas se este arquivo for rodado diretamente
if __name__ == "__main__":
    # --- Exercício 1a ---
    # Imprime separador e título
    print("\n" + "=" * 80)
    print("Exercício 1a)")
    print("y' = t*e^(3t) - 2y, 0 <= t <= 1, y(0) = 0, h = 0.5")

    # Define a função f(t, y) para o exercício
    def f_a(t, y):
        # Retorna t * e^(3t) - 2y
        return t * math.exp(3 * t) - 2 * y

    # Define a solução exata analítica
    def exata_a(t):
        # Solução: (1/5)te^(3t) - (1/25)e^(3t) + (1/25)e^(-2t)
        return (
            (1 / 5) * t * math.exp(3 * t)
            - (1 / 25) * math.exp(3 * t)
            + (1 / 25) * math.exp(-2 * t)
        )

    # Define parâmetros: a, b, alpha (y0), h
    a, b, alpha, h = 0, 1, 0, 0.5
    # Calcula N (número de passos) arredondando para garantir inteiro
    N = int(round((b - a) / h))

    # Executa o método do ponto médio
    metodo_ponto_medio(f_a, a, b, N, alpha, sol_exata=exata_a, mostrar_passos=True)

    # --- Exercício 1b ---
    # Imprime separador e título
    print("\n" + "=" * 80)
    print("Exercício 1b)")
    print("y' = 1 + (t - y)^2, 2 <= t <= 3, y(2) = 1, h = 0.5")

    # Define a função f(t, y)
    def f_b(t, y):
        # Retorna 1 + (t - y)^2
        return 1 + (t - y) ** 2

    # Define a solução exata analítica
    def exata_b(t):
        # Solução: t + 1 / (1 - t)
        return t + 1 / (1 - t)

    # Define parâmetros
    a, b, alpha, h = 2, 3, 1, 0.5
    # Calcula N
    N = int(round((b - a) / h))

    # Executa o método
    metodo_ponto_medio(f_b, a, b, N, alpha, sol_exata=exata_b, mostrar_passos=True)

    # --- Exercício 1c ---
    # Imprime separador e título
    print("\n" + "=" * 80)
    print("Exercício 1c)")
    print("y' = 1 + y/t, 1 <= t <= 2, y(1) = 2, h = 0.25")

    # Define a função f(t, y)
    def f_c(t, y):
        # Retorna 1 + y / t
        return 1 + y / t

    # Define a solução exata analítica
    def exata_c(t):
        # Solução: t * ln(t) + 2t
        return t * math.log(t) + 2 * t

    # Define parâmetros
    a, b, alpha, h = 1, 2, 2, 0.25
    # Calcula N
    N = int(round((b - a) / h))

    # Executa o método
    metodo_ponto_medio(f_c, a, b, N, alpha, sol_exata=exata_c, mostrar_passos=True)
