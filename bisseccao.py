import math


def formatar_numero(numero, decimais=8):
    """Formata número com um número específico de casas decimais."""
    # Retorna uma string formatada do número com a precisão definida em 'decimais'
    return f"{numero:.{decimais}f}"


def metodo_bisseccao(f, a, b, tolerancia, n_max_iter, mostrar_passos=False):
    """
    Algoritmo da Bisseccão para determinar uma solução de f(x) = 0.

    Args:
        f: Função contínua f(x) que queremos resolver.
        a: Extremidade esquerda do intervalo de busca [a, b].
        b: Extremidade direita do intervalo de busca [a, b].
        tolerancia: Tolerância desejada para o critério de parada.
        n_max_iter: Número máximo de iterações permitidas.
        mostrar_passos: Se True, imprime o progresso passo a passo no console.

    Returns:
        A solução aproximada 'p' ou None se o método falhar após n_max_iter iterações.
    """
    # Passo 1: Inicializa o contador de iterações em 1
    i = 1
    # Calcula o valor da função no ponto inicial 'a'
    f_a = f(a)

    # Verifica se o usuário deseja visualizar o passo a passo da execução
    if mostrar_passos:
        # Imprime uma mensagem indicando o início do processo e o intervalo selecionado
        print(f"Iniciando Método da Bissecção no intervalo [{a}, {b}]")
        # Imprime a tolerância e o número máximo de iterações configurados
        print(f"Tolerância: {tolerancia}, Máx Iterações: {n_max_iter}")
        # Imprime uma linha separadora para organização visual
        print("-" * 90)
        # Imprime o cabeçalho da tabela de resultados
        print(f"{'i':<5} {'a':<14} {'b':<14} {'p':<14} {'f(p)':<14} {'(b-a)/2':<14}")

    # Passo 2: Executa o laço enquanto o número de iterações 'i' for menor ou igual ao máximo permitido
    while i <= n_max_iter:
        # Passo 3: Calcula o ponto médio 'p' do intervalo atual [a, b]
        p = a + (b - a) / 2
        # Calcula o valor da função no ponto médio 'p'
        f_p = f(p)

        # Calcula o erro estimado (metade do comprimento do intervalo atual)
        erro = (b - a) / 2

        # Se a visualização de passos estiver ativa, imprime os dados da iteração atual
        if mostrar_passos:
            # Formata e imprime: iteração, a, b, p, f(p) e o erro
            print(
                f"{i:<5} {formatar_numero(a, 6):<14} {formatar_numero(b, 6):<14} "
                f"{formatar_numero(p, 6):<14} {formatar_numero(f_p, 6):<14} {formatar_numero(erro, 6):<14}"
            )

        # Passo 4: Verifica critério de parada (se f(p) é zero ou se o erro é menor que a tolerância)
        if f_p == 0 or erro < tolerancia:
            # Se a visualização estiver ativa, imprime mensagem de sucesso
            if mostrar_passos:
                # Linha separadora
                print("-" * 90)
                # Mensagem de conclusão
                print("Procedimento concluído com sucesso.")
            # Retorna o valor de 'p' encontrado como a raiz aproximada
            return p

        # Passo 5: Incrementa o contador de iterações para a próxima passagem
        i = i + 1

        # Passo 6: Decide qual subintervalo manter para a próxima iteração
        # Se f(a) e f(p) têm o mesmo sinal, a raiz está no intervalo [p, b]
        if f_a * f_p > 0:
            # O novo limite esquerdo 'a' passa a ser 'p'
            a = p
            # Atualiza o valor de f(a) para f(p), já que 'a' mudou
            f_a = f_p
        else:
            # Caso contrário, f(a) e f(p) têm sinais opostos, então a raiz está em [a, p]
            # O novo limite direito 'b' passa a ser 'p'
            b = p
            # f(a) não muda, pois 'a' continua sendo o mesmo

    # Passo 7: Se o laço terminar sem atingir a tolerância, imprime mensagem de falha
    print(f"O método falhou após N0 iterações, N0 = {n_max_iter}")
    # Retorna None indicando que não foi possível encontrar a raiz com a precisão/iterações dadas
    return None


# Bloco principal: código executado apenas se este arquivo for rodado diretamente
if __name__ == "__main__":
    # --- Exercício 1 ---
    # Imprime uma linha de separação visual
    print("\n" + "=" * 60)
    # Imprime o enunciado do Exercício 1
    print("Exercício 1: f(x) = sqrt(x) - cos(x) em [0, 1]. Determinar p3.")

    # Define a função matemática para o Exercício 1
    def f1(x):
        # Retorna raiz quadrada de x menos o cosseno de x
        return math.sqrt(x) - math.cos(x)

    # Chama o método da bisseção.
    # Determinar p3 significa iterar 3 vezes. Usamos n_max_iter=3 e tolerância muito baixa.
    metodo_bisseccao(f1, 0, 1, tolerancia=1e-10, n_max_iter=3, mostrar_passos=True)

    # --- Exercício 2 ---
    # Imprime uma linha de separação visual
    print("\n" + "=" * 60)
    # Imprime o enunciado do Exercício 2
    print("Exercício 2: f(x) = 3(x + 1)(x - 1/2)(x - 1) = 0. Determinar p3.")

    # Define a função polinomial para o Exercício 2
    def f2(x):
        # Retorna o valor do polinômio dado
        return 3 * (x + 1) * (x - 0.5) * (x - 1)

    # Executa para o item (a) do exercício 2
    print("\na) Intervalo [-2, 1.5]")
    # Chama o método com o intervalo especificado [-2, 1.5]
    metodo_bisseccao(f2, -2, 1.5, tolerancia=1e-10, n_max_iter=3, mostrar_passos=True)

    # Executa para o item (b) do exercício 2
    print("\nb) Intervalo [-1.25, 2.5]")
    # Chama o método com o intervalo especificado [-1.25, 2.5]
    metodo_bisseccao(
        f2, -1.25, 2.5, tolerancia=1e-10, n_max_iter=3, mostrar_passos=True
    )

    # --- Exercício 3 ---
    # Imprime uma linha de separação visual
    print("\n" + "=" * 60)
    # Imprime o enunciado do Exercício 3
    print("Exercício 3: x^3 - 7x^2 + 14x - 6 = 0. Precisão 10^-2.")

    # Define a função cúbica para o Exercício 3
    def f3(x):
        # Retorna x^3 - 7x^2 + 14x - 6
        return x**3 - 7 * x**2 + 14 * x - 6

    # Define a tolerância exigida de 10^-2
    tolerancia_ex3 = 1e-2
    # Define um número máximo de iterações suficiente para convergência
    n_max_ex3 = 100

    # Executa para o item (a) do exercício 3
    print("\na) Intervalo [0, 1]")
    # Chama o método no intervalo [0, 1] com a tolerância definida
    metodo_bisseccao(
        f3, 0, 1, tolerancia=tolerancia_ex3, n_max_iter=n_max_ex3, mostrar_passos=True
    )

    # Executa para o item (b) do exercício 3
    print("\nb) Intervalo [1, 3.2]")
    # Chama o método no intervalo [1, 3.2]
    metodo_bisseccao(
        f3, 1, 3.2, tolerancia=tolerancia_ex3, n_max_iter=n_max_ex3, mostrar_passos=True
    )

    # Executa para o item (c) do exercício 3
    print("\nc) Intervalo [3.2, 4]")
    # Chama o método no intervalo [3.2, 4]
    metodo_bisseccao(
        f3, 3.2, 4, tolerancia=tolerancia_ex3, n_max_iter=n_max_ex3, mostrar_passos=True
    )

    # --- Exercício 4 ---
    # Imprime uma linha de separação visual
    print("\n" + "=" * 60)
    # Imprime o enunciado do Exercício 4
    print("Exercício 4: x^4 - 2x^3 - 4x^2 + 4x + 4 = 0. Precisão 10^-2.")

    # Define a função quártica para o Exercício 4
    def f4(x):
        # Retorna x^4 - 2x^3 - 4x^2 + 4x + 4
        return x**4 - 2 * x**3 - 4 * x**2 + 4 * x + 4

    # Executa para o item (a) do exercício 4
    print("\na) Intervalo [-2, -1]")
    # Chama o método no intervalo [-2, -1]
    metodo_bisseccao(
        f4, -2, -1, tolerancia=tolerancia_ex3, n_max_iter=n_max_ex3, mostrar_passos=True
    )

    # Executa para o item (b) do exercício 4
    print("\nb) Intervalo [0, 2]")
    # Chama o método no intervalo [0, 2]
    metodo_bisseccao(
        f4, 0, 2, tolerancia=tolerancia_ex3, n_max_iter=n_max_ex3, mostrar_passos=True
    )

    # Executa para o item (c) do exercício 4
    print("\nc) Intervalo [2, 3]")
    # Chama o método no intervalo [2, 3]
    metodo_bisseccao(
        f4, 2, 3, tolerancia=tolerancia_ex3, n_max_iter=n_max_ex3, mostrar_passos=True
    )

    # Executa para o item (d) do exercício 4
    print("\nd) Intervalo [-1, 0]")
    # Chama o método no intervalo [-1, 0]
    metodo_bisseccao(
        f4, -1, 0, tolerancia=tolerancia_ex3, n_max_iter=n_max_ex3, mostrar_passos=True
    )
