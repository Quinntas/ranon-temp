import math  # Importa o módulo de matemática para funções como exp, log, etc.


def formatar_numero(num, decimais=8):
    """Formata número com um número específico de casas decimais."""
    return f"{num:.{decimais}f}"  # Retorna o número formatado como string com a precisão especificada.


def runge_kutta_4(f, a, b, N, alpha, sol_exata=None, mostrar_passos=False):
    """
    Método de Runge-Kutta de quarta ordem para resolver o PVI: y' = f(t, y).

    Args:
        f: Função f(t, y) que define a derivada y'.
        a: Extremidade esquerda do intervalo.
        b: Extremidade direita do intervalo.
        N: Número de passos (inteiro).
        alpha: Condição inicial y(a).
        sol_exata: Função da solução exata y(t) para comparação (opcional).
        mostrar_passos: Se True, mostra a tabela de resultados.

    Returns:
        Lista de tuplas (t, w) contendo as aproximações.
    """
    # Passo 1: Calcular o tamanho do passo h
    h = (
        (b - a) / N
    )  # O tamanho do passo é a largura total do intervalo dividida pelo número de passos.
    t = a  # Define o tempo inicial t como o início do intervalo 'a'.
    w = alpha  # Define a aproximação inicial w como a condição inicial 'alpha'.

    resultados = [(t, w)]  # Inicializa a lista de resultados com o ponto inicial.

    if mostrar_passos:  # Verifica se o usuário deseja ver a tabela de passos.
        print(
            f"Método de Runge-Kutta (Ordem 4): Intervalo [{a}, {b}], N = {N}, h = {h}"
        )  # Imprime os parâmetros do método.
        print(f"Condição inicial: y({a}) = {alpha}")  # Imprime a condição inicial.
        print("-" * 110)  # Imprime uma linha separadora.

        # Define o cabeçalho da tabela.
        cabecalho = f"{'i':<5} {'t':<10} {'w (aprox)':<15} {'K1':<12} {'K2':<12} {'K3':<12} {'K4':<12}"
        if sol_exata:  # Se a solução exata for fornecida, adiciona colunas para o valor exato e o erro.
            cabecalho += (
                f" {'y (exato)':<15} {'Erro Abs':<15}"  # Adiciona colunas extras.
            )
        print(cabecalho)  # Imprime o cabeçalho.

        # Prepara a linha inicial para impressão (iteração 0).
        linha = f"{0:<5} {formatar_numero(t, 6):<10} {formatar_numero(w, 8):<15} {'-':<12} {'-':<12} {'-':<12} {'-':<12}"
        if sol_exata:  # Se houver solução exata.
            y_real = sol_exata(t)  # Calcula o valor exato em t.
            erro = abs(w - y_real)  # Calcula o erro absoluto.
            linha += f" {formatar_numero(y_real, 8):<15} {formatar_numero(erro, 8):<15}"  # Adiciona exato e erro à linha.
        print(linha)  # Imprime a primeira linha da tabela.

    # Passo 2: Loop para cada passo de i = 1 até N.
    for i in range(1, N + 1):
        # Passo 3: Calcular os coeficientes K1, K2, K3, K4.
        K1 = h * f(t, w)  # Calcula K1 baseado na inclinação no início do intervalo.
        K2 = h * f(
            t + h / 2, w + K1 / 2
        )  # Calcula K2 usando o ponto médio (primeira estimativa).
        K3 = h * f(
            t + h / 2, w + K2 / 2
        )  # Calcula K3 usando o ponto médio (segunda estimativa).
        K4 = h * f(t + h, w + K3)  # Calcula K4 usando o final do intervalo.

        # Passo 4: Atualizar w e t.
        w = (
            w + (K1 + 2 * K2 + 2 * K3 + K4) / 6
        )  # Calcula o novo valor de w usando a média ponderada dos Ks.
        t = a + i * h  # Atualiza o tempo t para o próximo passo.

        # Passo 5: Armazenar o resultado.
        resultados.append((t, w))  # Adiciona o par (t, w) à lista de resultados.

        if mostrar_passos:  # Se for para mostrar os passos.
            # Formata a linha atual com os valores calculados.
            linha = (
                f"{i:<5} {formatar_numero(t, 6):<10} {formatar_numero(w, 8):<15} "
                f"{formatar_numero(K1, 5):<12} {formatar_numero(K2, 5):<12} "
                f"{formatar_numero(K3, 5):<12} {formatar_numero(K4, 5):<12}"
            )
            if sol_exata:  # Se houver solução exata.
                y_real = sol_exata(t)  # Calcula o valor exato.
                erro = abs(w - y_real)  # Calcula o erro.
                linha += f" {formatar_numero(y_real, 8):<15} {formatar_numero(erro, 8):<15}"  # Adiciona à linha.
            print(linha)  # Imprime a linha da iteração atual.

    if mostrar_passos:  # Se mostrou os passos.
        print("-" * 110)  # Imprime uma linha finalizadora.

    return resultados  # Retorna a lista completa de aproximações.


if __name__ == "__main__":
    # --- Exercício 1a ---
    print("\n" + "=" * 60)  # Imprime separador.
    print("Exercício 1a)")  # Identifica o exercício.
    print("y' = t*e^(3t) - 2y, 0 <= t <= 1, y(0) = 0, h = 0.5")  # Descreve o problema.

    def f_a(t, y):
        """Define a função f(t, y) para o exercício 1a."""
        return t * math.exp(3 * t) - 2 * y  # Retorna o valor da derivada.

    def exata_a(t):
        """Define a solução exata para o exercício 1a."""
        return (
            (1 / 5) * t * math.exp(3 * t)
            - (1 / 25) * math.exp(3 * t)
            + (1 / 25) * math.exp(-2 * t)
        )  # Fórmula da solução exata.

    a, b, alpha, h = (
        0,
        1,
        0,
        0.5,
    )  # Define os parâmetros: intervalo [0, 1], y(0)=0, passo h=0.5.
    N = int(round((b - a) / h))  # Calcula o número de passos N.
    runge_kutta_4(
        f_a, a, b, N, alpha, sol_exata=exata_a, mostrar_passos=True
    )  # Executa o método.

    # --- Exercício 1b ---
    print("\n" + "=" * 60)  # Imprime separador.
    print("Exercício 1b)")  # Identifica o exercício.
    print("y' = 1 + (t - y)^2, 2 <= t <= 3, y(2) = 1, h = 0.5")  # Descreve o problema.

    def f_b(t, y):
        """Define a função f(t, y) para o exercício 1b."""
        return 1 + (t - y) ** 2  # Retorna o valor da derivada.

    def exata_b(t):
        """Define a solução exata para o exercício 1b."""
        # y(t) = t + 1 / (1 - t)
        return t + 1 / (1 - t)  # Fórmula da solução exata.

    a, b, alpha, h = (
        2,
        3,
        1,
        0.5,
    )  # Define os parâmetros: intervalo [2, 3], y(2)=1, passo h=0.5.
    N = int(round((b - a) / h))  # Calcula o número de passos N.
    runge_kutta_4(
        f_b, a, b, N, alpha, sol_exata=exata_b, mostrar_passos=True
    )  # Executa o método.

    # --- Exercício 1c ---
    print("\n" + "=" * 60)  # Imprime separador.
    print("Exercício 1c)")  # Identifica o exercício.
    print("y' = 1 + y/t, 1 <= t <= 2, y(1) = 2, h = 0.25")  # Descreve o problema.

    def f_c(t, y):
        """Define a função f(t, y) para o exercício 1c."""
        return 1 + y / t  # Retorna o valor da derivada.

    def exata_c(t):
        """Define a solução exata para o exercício 1c."""
        return t * math.log(t) + 2 * t  # Fórmula da solução exata.

    a, b, alpha, h = (
        1,
        2,
        2,
        0.25,
    )  # Define os parâmetros: intervalo [1, 2], y(1)=2, passo h=0.25.
    N = int(round((b - a) / h))  # Calcula o número de passos N.
    runge_kutta_4(
        f_c, a, b, N, alpha, sol_exata=exata_c, mostrar_passos=True
    )  # Executa o método.

    # --- Exercício 1d ---
    print("\n" + "=" * 60)  # Imprime separador.
    print("Exercício 1d)")  # Identifica o exercício.
    print("y' = e^(t-y), 0 <= t <= 1, y(0) = 1, h = 0.5")  # Descreve o problema.

    def f_d(t, y):
        """Define a função f(t, y) para o exercício 1d."""
        return math.exp(t - y)  # Retorna o valor da derivada.

    def exata_d(t):
        """Define a solução exata para o exercício 1d."""
        return math.log(math.exp(t) + math.e - 1)  # Fórmula da solução exata.

    a, b, alpha, h = (
        0,
        1,
        1,
        0.5,
    )  # Define os parâmetros: intervalo [0, 1], y(0)=1, passo h=0.5.
    N = int(round((b - a) / h))  # Calcula o número de passos N.
    runge_kutta_4(
        f_d, a, b, N, alpha, sol_exata=exata_d, mostrar_passos=True
    )  # Executa o método.

    # --- Exercício 1e ---
    print("\n" + "=" * 60)  # Imprime separador.
    print("Exercício 1e)")  # Identifica o exercício.
    print(
        "y' = (2 - 2ty) / (t^2 + 1), 0 <= t <= 1, y(0) = 1, h = 0.1"
    )  # Descreve o problema.

    def f_e(t, y):
        """Define a função f(t, y) para o exercício 1e."""
        return (2 - 2 * t * y) / (t**2 + 1)  # Retorna o valor da derivada.

    def exata_e(t):
        """Define a solução exata para o exercício 1e."""
        return (2 * t + 1) / (t**2 + 1)  # Fórmula da solução exata.

    a, b, alpha, h = (
        0,
        1,
        1,
        0.1,
    )  # Define os parâmetros: intervalo [0, 1], y(0)=1, passo h=0.1.
    N = int(round((b - a) / h))  # Calcula o número de passos N.
    runge_kutta_4(
        f_e, a, b, N, alpha, sol_exata=exata_e, mostrar_passos=True
    )  # Executa o método.
