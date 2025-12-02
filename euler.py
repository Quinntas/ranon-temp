import math  # Importa a biblioteca math para funções matemáticas como exp, sin, cos


# Define uma função auxiliar para formatar a saída numérica
def formatar_numero(num, decimais=8):
    """Formata número com um número específico de casas decimais."""
    # Retorna o número formatado como string com a precisão definida
    return f"{num:.{decimais}f}"


# Define a função principal que implementa o Método de Euler
def metodo_euler(f, a, b, N, alpha, mostrar_passos=False):
    """
    Método de Euler para resolver o PVI: y' = f(t, y), a <= t <= b, y(a) = alpha.

    Args:
        f: Função f(t, y) que define a derivada y'.
        a: Extremidade esquerda do intervalo (tempo inicial).
        b: Extremidade direita do intervalo (tempo final).
        N: Número de passos (subintervalos).
        alpha: Condição inicial y(a).
        mostrar_passos: Se True, mostra a tabela de resultados no console.

    Returns:
        Lista de tuplas (t, w) contendo as aproximações calculadas.
    """
    # Passo 1: Calcula o tamanho do passo h
    h = (b - a) / N
    # Inicializa a variável t com o tempo inicial a
    t = a
    # Inicializa a aproximação w com a condição inicial alpha
    w = alpha

    # Cria uma lista para armazenar os resultados, começando com o ponto inicial
    resultados = [(t, w)]

    # Verifica se deve mostrar a tabela passo a passo
    if mostrar_passos:
        # Imprime os parâmetros do método
        print(f"Método de Euler: Intervalo [{a}, {b}], N = {N}, h = {h}")
        # Imprime a condição inicial
        print(f"Condição inicial: y({a}) = {alpha}")
        # Imprime uma linha separadora
        print("-" * 60)
        # Imprime o cabeçalho da tabela
        print(f"{'i':<5} {'t':<15} {'w (aprox)':<15}")
        # Imprime a linha correspondente ao passo 0 (condição inicial)
        print(f"{0:<5} {formatar_numero(t, 6):<15} {formatar_numero(w, 8):<15}")

    # Passo 2: Inicia o loop de 1 até N para calcular os próximos passos
    for i in range(1, N + 1):
        # Passo 3: Calcula a nova aproximação w
        # A fórmula de Euler é: w_{i+1} = w_i + h * f(t_i, w_i)
        # Importante: f(t, w) usa os valores do passo anterior (t_{i-1}, w_{i-1})
        w = w + h * f(t, w)

        # Atualiza o tempo t para o próximo passo: t_{i} = a + i * h
        t = a + i * h

        # Passo 4: Adiciona o par (t, w) calculado à lista de resultados
        resultados.append((t, w))

        # Se solicitado, imprime os valores da iteração atual
        if mostrar_passos:
            # Imprime i, t e w formatados
            print(f"{i:<5} {formatar_numero(t, 6):<15} {formatar_numero(w, 8):<15}")

    # Se mostrou passos, imprime uma linha final de fechamento
    if mostrar_passos:
        print("-" * 60)

    # Retorna a lista completa com a trajetória da solução aproximada
    return resultados


# Bloco principal: executa apenas se o arquivo for rodado diretamente
if __name__ == "__main__":
    # --- Exercício 1a ---
    # Imprime separador visual
    print("\n" + "=" * 60)
    # Imprime o enunciado do Exercício 1a
    print("Exercício 1a)")
    print("y' = t*e^(3t) - 2y, 0 <= t <= 1, y(0) = 0, h = 0.5")

    # Define a função da derivada f(t, y) para o exercício 1a
    def f_a(t, y):
        # Retorna t * exp(3t) - 2y
        return t * math.exp(3 * t) - 2 * y

    # Define os parâmetros: intervalo [0, 1], y(0)=0, passo h=0.5
    a, b, alpha, h = 0, 1, 0, 0.5
    # Calcula o número de passos N
    N = int((b - a) / h)
    # Executa o método de Euler
    metodo_euler(f_a, a, b, N, alpha, mostrar_passos=True)

    # --- Exercício 1b ---
    # Imprime separador visual
    print("\n" + "=" * 60)
    # Imprime o enunciado do Exercício 1b
    print("Exercício 1b)")
    print("y' = 1 + (t - y)^2, 2 <= t <= 3, y(2) = 1, h = 0.5")

    # Define a função da derivada f(t, y) para o exercício 1b
    def f_b(t, y):
        # Retorna 1 + (t - y)^2
        return 1 + (t - y) ** 2

    # Define os parâmetros: intervalo [2, 3], y(2)=1, passo h=0.5
    a, b, alpha, h = 2, 3, 1, 0.5
    # Calcula N
    N = int((b - a) / h)
    # Executa o método de Euler
    metodo_euler(f_b, a, b, N, alpha, mostrar_passos=True)

    # --- Exercício 1c ---
    # Imprime separador visual
    print("\n" + "=" * 60)
    # Imprime o enunciado do Exercício 1c
    print("Exercício 1c)")
    print("y' = 1 + y/t, 1 <= t <= 2, y(1) = 2, h = 0.25")

    # Define a função da derivada f(t, y) para o exercício 1c
    def f_c(t, y):
        # Retorna 1 + y/t
        return 1 + y / t

    # Define os parâmetros: intervalo [1, 2], y(1)=2, passo h=0.25
    a, b, alpha, h = 1, 2, 2, 0.25
    # Calcula N
    N = int((b - a) / h)
    # Executa o método de Euler
    metodo_euler(f_c, a, b, N, alpha, mostrar_passos=True)

    # --- Exercício 1d ---
    # Imprime separador visual
    print("\n" + "=" * 60)
    # Imprime o enunciado do Exercício 1d
    print("Exercício 1d)")
    print("y' = cos(2t) + sin(3t), 0 <= t <= 1, y(0) = 1, h = 0.25")

    # Define a função da derivada f(t, y) para o exercício 1d
    def f_d(t, y):
        # Retorna cos(2t) + sin(3t)
        return math.cos(2 * t) + math.sin(3 * t)

    # Define os parâmetros: intervalo [0, 1], y(0)=1, passo h=0.25
    a, b, alpha, h = 0, 1, 1, 0.25
    # Calcula N
    N = int((b - a) / h)
    # Executa o método de Euler
    metodo_euler(f_d, a, b, N, alpha, mostrar_passos=True)

    # --- Exercício 1e ---
    # Imprime separador visual
    print("\n" + "=" * 60)
    # Imprime o enunciado do Exercício 1e
    print("Exercício 1e)")
    print("y' = e^(t-y), 0 <= t <= 1, y(0) = 1, h = 0.5")

    # Define a função da derivada f(t, y) para o exercício 1e
    def f_e(t, y):
        # Retorna e^(t - y)
        return math.exp(t - y)

    # Define os parâmetros: intervalo [0, 1], y(0)=1, passo h=0.5
    a, b, alpha, h = 0, 1, 1, 0.5
    # Calcula N
    N = int((b - a) / h)
    # Executa o método de Euler
    metodo_euler(f_e, a, b, N, alpha, mostrar_passos=True)
