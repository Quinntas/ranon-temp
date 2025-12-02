import math  # Importa a biblioteca math para funções como exp, log, etc.


# Função auxiliar para formatar a saída dos números
def formatar_numero(num, decimais=8):
    """Formata número com um número específico de casas decimais."""
    # Retorna o número convertido para string com a precisão decimal definida
    return f"{num:.{decimais}f}"


# Implementação do Método de Euler Modificado (também conhecido como método de Heun)
def metodo_euler_modificado(f, a, b, N, alpha, sol_exata=None, mostrar_passos=False):
    """
    Método de Euler Modificado para resolver o PVI: y' = f(t, y).
    Fórmula: w_{i+1} = w_i + (h/2) * [f(t_i, w_i) + f(t_{i+1}, w_i + h*f(t_i, w_i))]

    Args:
        f: A função f(t, y) que define a derivada.
        a: Início do intervalo de tempo.
        b: Fim do intervalo de tempo.
        N: Número de passos (subintervalos).
        alpha: Condição inicial y(a).
        sol_exata: Função da solução exata (opcional, para cálculo de erro).
        mostrar_passos: Booleano para ativar a impressão da tabela passo a passo.

    Returns:
        Uma lista de tuplas (t, w) contendo a solução numérica.
    """
    # Passo 1: Calcula o tamanho do passo h
    h = (b - a) / N
    # Inicializa a variável t com o tempo inicial a
    t = a
    # Inicializa a aproximação w com a condição inicial alpha
    w = alpha
    # Cria a lista de resultados e adiciona o ponto inicial
    resultados = [(t, w)]

    # Se a visualização de passos estiver ativa, imprime o cabeçalho
    if mostrar_passos:
        # Imprime informações sobre os parâmetros do método
        print(f"Método de Euler Modificado: Intervalo [{a}, {b}], N = {N}, h = {h}")
        # Imprime a condição inicial
        print(f"Condição inicial: y({a}) = {alpha}")
        # Imprime linha separadora
        print("-" * 100)
        # Define os títulos das colunas
        cabecalho = f"{'i':<5} {'t':<10} {'w (aprox)':<15}"
        # Se houver solução exata, adiciona colunas de comparação
        if sol_exata:
            cabecalho += f" {'y (exato)':<15} {'Erro Abs':<15}"
        # Imprime o cabeçalho
        print(cabecalho)

        # Prepara a linha de dados para o passo 0 (inicial)
        linha = f"{0:<5} {formatar_numero(t, 6):<10} {formatar_numero(w, 8):<15}"
        # Se houver solução exata, calcula o erro inicial
        if sol_exata:
            # Calcula valor exato
            y_real = sol_exata(t)
            # Calcula erro absoluto
            erro = abs(w - y_real)
            # Adiciona à linha de impressão
            linha += f" {formatar_numero(y_real, 8):<15} {formatar_numero(erro, 8):<15}"
        # Imprime a primeira linha
        print(linha)

    # Inicia o loop para os passos de 1 até N
    for i in range(1, N + 1):
        # --- Passo de Euler Modificado ---

        # Armazena o tempo atual t_i antes de atualizar
        t_atual = t
        # Calcula o próximo tempo t_{i+1}
        t_proximo = a + i * h

        # Passo preditor: Estima w_{i+1} usando o método de Euler simples
        # predicao = w_i + h * f(t_i, w_i)
        predicao_euler = w + h * f(t_atual, w)

        # Passo corretor: Calcula w_{i+1} usando a média das inclinações
        # A inclinação é a média entre f no ponto atual e f no ponto predito
        # w = w + (h/2) * [ f(t_i, w_i) + f(t_{i+1}, predicao) ]
        w = w + (h / 2) * (f(t_atual, w) + f(t_proximo, predicao_euler))

        # Atualiza a variável t para o novo tempo
        t = t_proximo

        # Adiciona o novo ponto à lista de resultados
        resultados.append((t, w))

        # Se solicitado, imprime os dados da iteração atual
        if mostrar_passos:
            # Formata os dados básicos
            linha = f"{i:<5} {formatar_numero(t, 6):<10} {formatar_numero(w, 8):<15}"
            # Se houver solução exata, calcula e anexa o erro
            if sol_exata:
                y_real = sol_exata(t)
                erro = abs(w - y_real)
                linha += (
                    f" {formatar_numero(y_real, 8):<15} {formatar_numero(erro, 8):<15}"
                )
            # Imprime a linha
            print(linha)

    # Imprime linha final se mostrou a tabela
    if mostrar_passos:
        print("-" * 100)

    # Retorna a lista com a trajetória completa
    return resultados


# Bloco principal de execução
if __name__ == "__main__":
    # --- Exercício 1a ---
    # Imprime separador e título
    print("\n" + "=" * 80)
    print("Exercício 1a)")
    print("y' = t*e^(3t) - 2y, 0 <= t <= 1, y(0) = 0, h = 0.5")

    # Define a função f(t, y) para o problema 1a
    def f_a(t, y):
        # Retorna t * exp(3t) - 2y
        return t * math.exp(3 * t) - 2 * y

    # Define a solução exata analítica
    def exata_a(t):
        # Solução dada: (1/5)te^(3t) - (1/25)e^(3t) + (1/25)e^(-2t)
        return (
            (1 / 5) * t * math.exp(3 * t)
            - (1 / 25) * math.exp(3 * t)
            + (1 / 25) * math.exp(-2 * t)
        )

    # Configura parâmetros: intervalo, condição inicial e passo
    a, b, alpha, h = 0, 1, 0, 0.5
    # Calcula número de passos N
    N = int(round((b - a) / h))

    # Executa o método
    metodo_euler_modificado(f_a, a, b, N, alpha, sol_exata=exata_a, mostrar_passos=True)

    # --- Exercício 1b ---
    # Imprime separador e título
    print("\n" + "=" * 80)
    print("Exercício 1b)")
    print("y' = 1 + (t - y)^2, 2 <= t <= 3, y(2) = 1, h = 0.5")

    # Define a função f(t, y) para o problema 1b
    def f_b(t, y):
        # Retorna 1 + (t - y)^2
        return 1 + (t - y) ** 2

    # Define a solução exata analítica
    def exata_b(t):
        # Solução dada: t + 1/(1-t)
        return t + 1 / (1 - t)

    # Configura parâmetros
    a, b, alpha, h = 2, 3, 1, 0.5
    # Calcula número de passos N
    N = int(round((b - a) / h))

    # Executa o método
    metodo_euler_modificado(f_b, a, b, N, alpha, sol_exata=exata_b, mostrar_passos=True)

    # --- Exercício 1c ---
    # Imprime separador e título
    print("\n" + "=" * 80)
    print("Exercício 1c)")
    print("y' = 1 + y/t, 1 <= t <= 2, y(1) = 2, h = 0.25")

    # Define a função f(t, y) para o problema 1c
    def f_c(t, y):
        # Retorna 1 + y/t
        return 1 + y / t

    # Define a solução exata analítica
    def exata_c(t):
        # Solução dada: t*ln(t) + 2t
        return t * math.log(t) + 2 * t

    # Configura parâmetros
    a, b, alpha, h = 1, 2, 2, 0.25
    # Calcula número de passos N
    N = int(round((b - a) / h))

    # Executa o método
    metodo_euler_modificado(f_c, a, b, N, alpha, sol_exata=exata_c, mostrar_passos=True)
