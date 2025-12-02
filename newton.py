import math  # Importa o módulo math para usar funções matemáticas como cos, sin, exp, log


# Define uma função auxiliar para formatar a saída dos números
def formatar_numero(numero, decimais=8):
    """Formata número com um número específico de casas decimais."""
    # Retorna o número formatado como string com a quantidade de casas decimais especificada
    return f"{numero:.{decimais}f}"


# Define a função principal que implementa o Método de Newton
def metodo_newton(f, df, p0, tolerancia, n_max_iter, mostrar_passos=False):
    """
    Algoritmo do Método de Newton para determinar uma solução de f(x) = 0.

    Args:
        f: A função f(x) cujas raízes queremos encontrar.
        df: A derivada da função, f'(x).
        p0: A aproximação inicial (chute inicial).
        tolerancia: O valor de tolerância (TOL) para o critério de parada.
        n_max_iter: O número máximo de iterações permitidas (N0).
        mostrar_passos: Booleano para decidir se imprime o passo a passo no console.

    Returns:
        A solução aproximada p ou None se o método falhar.
    """
    # Passo 1: Inicializa o contador de iterações i com 1
    i = 1

    # Verifica se o usuário quer ver os passos da execução
    if mostrar_passos:
        # Imprime mensagem inicial com o valor de p0
        print(f"Iniciando Método de Newton. p0 inicial: {p0}")
        # Imprime os parâmetros de tolerância e iterações máximas
        print(f"Tolerância: {tolerancia}, Máx Iterações: {n_max_iter}")
        # Imprime uma linha separadora para organizar a saída
        print("-" * 105)
        # Imprime o cabeçalho da tabela com as colunas relevantes
        print(
            f"{'i':<5} {'p0':<15} {'f(p0)':<15} {"f'(p0)":<15} {'p':<15} {'|p-p0|':<15}"
        )

    # Passo 2: Inicia o loop enquanto o contador i for menor ou igual ao máximo de iterações N0
    while i <= n_max_iter:
        # Calcula o valor da função f no ponto atual p0
        f_val = f(p0)
        # Calcula o valor da derivada f' no ponto atual p0
        df_val = df(p0)

        # Verifica se a derivada é zero para evitar divisão por zero
        if df_val == 0:
            # Imprime mensagem de erro se a derivada for nula
            print("Erro: Derivada zero. O método falhou.")
            # Retorna None indicando falha
            return None

        # Passo 3: Calcula a nova aproximação p usando a fórmula de Newton: p = p0 - f(p0)/f'(p0)
        p = p0 - (f_val / df_val)

        # Calcula o erro absoluto entre a nova aproximação e a anterior
        erro = abs(p - p0)

        # Se a opção de mostrar passos estiver ativa
        if mostrar_passos:
            # Imprime os valores da iteração atual formatados
            print(
                f"{i:<5} {formatar_numero(p0):<15} {formatar_numero(f_val):<15} "
                f"{formatar_numero(df_val):<15} {formatar_numero(p):<15} {formatar_numero(erro):<15}"
            )

        # Passo 4: Verifica o critério de parada: se o erro for menor que a tolerância
        if erro < tolerancia:
            # Se mostrar passos estiver ativo
            if mostrar_passos:
                # Imprime linha separadora final
                print("-" * 105)
                # Imprime mensagem de sucesso com a raiz encontrada
                print(f"Procedimento concluído com sucesso. Raiz aproximada: {p}")
            # Retorna o valor de p encontrado como solução
            return p

        # Passo 5: Incrementa o contador de iterações
        i = i + 1

        # Passo 6: Atualiza p0 com o novo valor p para a próxima iteração
        p0 = p

    # Passo 7: Se o loop terminar sem atingir a tolerância, imprime mensagem de falha
    print(f"O método falhou após N0 iterações, N0 = {n_max_iter}")
    # Retorna None indicando que o método não convergiu
    return None


# Bloco principal de execução, roda apenas se o arquivo for executado diretamente
if __name__ == "__main__":
    # Define a tolerância padrão para os exercícios (10^-4)
    tolerancia = 1e-4
    # Define o número máximo de iterações sugerido (n=5)
    n_max = 5

    # ---------------------------------------------------------
    # Imprime separador visual para o Exercício 1a
    print("\n" + "=" * 60)
    # Imprime o enunciado do Exercício 1a
    print("Exercício 1a: x^3 - 2x^2 - 5 = 0, [1, 4]")
    # Define a função f(x) = x^3 - 2x^2 - 5 usando lambda
    f_a = lambda x: x**3 - 2 * x**2 - 5
    # Define a derivada f'(x) = 3x^2 - 4x usando lambda
    df_a = lambda x: 3 * x**2 - 4 * x
    # Define p0 como o ponto médio do intervalo [1, 4] -> (1+4)/2 = 2.5
    p0_a = (1 + 4) / 2
    # Chama o método de Newton com os parâmetros definidos
    metodo_newton(f_a, df_a, p0_a, tolerancia, n_max, True)

    # ---------------------------------------------------------
    # Imprime separador visual para o Exercício 1b
    print("\n" + "=" * 60)
    # Imprime o enunciado do Exercício 1b
    print("Exercício 1b: x^3 + 3x^2 - 1 = 0, [-3, -2]")
    # Define a função f(x) = x^3 + 3x^2 - 1
    f_b = lambda x: x**3 + 3 * x**2 - 1
    # Define a derivada f'(x) = 3x^2 + 6x
    df_b = lambda x: 3 * x**2 + 6 * x
    # Define p0 como o ponto médio do intervalo [-3, -2] -> -2.5
    p0_b = (-3 + -2) / 2
    # Chama o método de Newton
    metodo_newton(f_b, df_b, p0_b, tolerancia, n_max, True)

    # ---------------------------------------------------------
    # Imprime separador visual para o Exercício 1c
    print("\n" + "=" * 60)
    # Imprime o enunciado do Exercício 1c
    print("Exercício 1c: x - cos(x) = 0, [0, pi/2]")
    # Define a função f(x) = x - cos(x)
    f_c = lambda x: x - math.cos(x)
    # Define a derivada f'(x) = 1 + sin(x) (derivada de -cos é sin)
    df_c = lambda x: 1 + math.sin(x)
    # Define p0 como o ponto médio do intervalo [0, pi/2]
    p0_c = (0 + math.pi / 2) / 2
    # Chama o método de Newton
    metodo_newton(f_c, df_c, p0_c, tolerancia, n_max, True)

    # ---------------------------------------------------------
    # Imprime separador visual para o Exercício 1d
    print("\n" + "=" * 60)
    # Imprime o enunciado do Exercício 1d
    print("Exercício 1d: x - 0.8 - 0.2sen(x) = 0, [0, pi/2]")
    # Define a função f(x) = x - 0.8 - 0.2sin(x)
    f_d = lambda x: x - 0.8 - 0.2 * math.sin(x)
    # Define a derivada f'(x) = 1 - 0.2cos(x)
    df_d = lambda x: 1 - 0.2 * math.cos(x)
    # Define p0 como o ponto médio do intervalo [0, pi/2]
    p0_d = (0 + math.pi / 2) / 2
    # Chama o método de Newton
    metodo_newton(f_d, df_d, p0_d, tolerancia, n_max, True)

    # ---------------------------------------------------------
    # Imprime separador visual para o Exercício 1e
    print("\n" + "=" * 60)
    # Imprime o enunciado do Exercício 1e
    print("Exercício 1e: e^x + 2^(-x) + 2cos(x) - 6 = 0, [1, 2]")
    # Define a função f(x) = e^x + 2^(-x) + 2cos(x) - 6
    f_e = lambda x: math.exp(x) + 2 ** (-x) + 2 * math.cos(x) - 6
    # Define a derivada f'(x). Derivada de 2^(-x) é 2^(-x)*ln(2)*(-1)
    df_e = lambda x: math.exp(x) - (2 ** (-x) * math.log(2)) - 2 * math.sin(x)
    # Define p0 como o ponto médio do intervalo [1, 2] -> 1.5
    p0_e = (1 + 2) / 2
    # Chama o método de Newton
    metodo_newton(f_e, df_e, p0_e, tolerancia, n_max, True)

    # ---------------------------------------------------------
    # Imprime separador visual para o Exercício 1f
    print("\n" + "=" * 60)
    # Imprime o enunciado do Exercício 1f. Intervalo corrigido para [1.3, 2]
    print("Exercício 1f: ln(x - 1) + cos(x - 1) = 0, [1.3, 2]")
    # Define a função f(x) = ln(x - 1) + cos(x - 1)
    f_f = lambda x: math.log(x - 1) + math.cos(x - 1)
    # Define a derivada f'(x). Derivada de ln(u) é u'/u.
    df_f = lambda x: (1 / (x - 1)) - math.sin(x - 1)
    # Define p0 como o ponto médio do intervalo [1.3, 2] -> 1.65
    p0_f = (1.3 + 2) / 2
    # Chama o método de Newton
    metodo_newton(f_f, df_f, p0_f, tolerancia, n_max, True)
