import math  # Importa o módulo de matemática para operações como exp, log, etc.


def formatar_numero(num, decimais=8):
    """Formata número com um número específico de casas decimais sem notação científica."""
    return f"{num:.{decimais}f}"  # Retorna a string formatada com a precisão decimal especificada.


def adams_bashforth_explicito(
    f, a, b, N, valores_iniciais, ordem, mostrar_passos=False
):
    """
    Métodos explícitos de Adams-Bashforth usando valores iniciais fornecidos.
    """
    if ordem not in [2, 3, 4]:  # Verifica se a ordem solicitada é válida (2, 3 ou 4).
        raise ValueError(
            "A ordem deve ser 2, 3 ou 4."
        )  # Lança erro se a ordem for inválida.
    if (
        len(valores_iniciais) != ordem
    ):  # Verifica se a quantidade de valores iniciais corresponde à ordem.
        raise ValueError(
            f"Para a ordem {ordem}, são necessários {ordem} valores iniciais. Foram fornecidos {len(valores_iniciais)}."
        )  # Mensagem de erro explicativa.

    h = (b - a) / N  # Calcula o tamanho do passo h.
    t = [
        a + i * h for i in range(N + 1)
    ]  # Cria a lista de pontos de tempo t [t0, t1, ..., tN].
    w = [0.0] * (N + 1)  # Inicializa a lista de aproximações w com zeros.

    for i in range(
        ordem
    ):  # Loop para preencher os primeiros valores de w com os valores iniciais fornecidos.
        w[i] = valores_iniciais[i]  # Atribui o valor inicial correspondente.

    f_values = [
        f(t[i], w[i]) for i in range(ordem)
    ]  # Calcula os valores iniciais da função f(t, y) necessários para o método.
    m = (
        ordem - 1
    )  # Define o índice inicial para o loop principal (o primeiro passo que precisa ser calculado).

    if mostrar_passos:  # Se a opção de mostrar passos estiver ativada.
        print("\n--- Início dos Cálculos Passo a Passo ---")  # Imprime cabeçalho.
        # Mostra os valores iniciais de f(t,y)
        for i in range(ordem):  # Loop para imprimir os valores iniciais de f.
            print(
                f"f(t{i}, w{i}) = f({formatar_numero(t[i], 2)}, {formatar_numero(w[i])}) = {formatar_numero(f_values[i])}"
            )  # Imprime f(ti, wi).
        print("-" * 60)  # Imprime linha separadora.

    for i in range(m, N):  # Loop principal para calcular de w[ordem] até w[N].
        if mostrar_passos:  # Se deve mostrar passos.
            print(
                f"Cálculo de w{i + 1} (em t{i + 1}={formatar_numero(t[i + 1], 2)}):"
            )  # Imprime qual passo está sendo calculado.

        w_novo = 0.0  # Variável para armazenar o novo valor de w.
        if ordem == 2:  # Se for o método de 2ª ordem.
            # Fórmula: w[i+1] = w[i] + (h/2) * (3f[i] - f[i-1])
            w_novo = w[i] + (h / 2) * (3 * f_values[i] - f_values[i - 1])
            if mostrar_passos:  # Detalhes do cálculo.
                print(
                    f"  w{i + 1} = w{i} + (h/2) * [3*f(t{i}, w{i}) - f(t{i - 1}, w{i - 1})]"
                )
                print(
                    f"       = {formatar_numero(w[i])} + ({formatar_numero(h / 2)}) * [3*({formatar_numero(f_values[i])}) - ({formatar_numero(f_values[i - 1])})]"
                )

        elif ordem == 3:  # Se for o método de 3ª ordem.
            # Fórmula: w[i+1] = w[i] + (h/12) * (23f[i] - 16f[i-1] + 5f[i-2])
            w_novo = w[i] + (h / 12) * (
                23 * f_values[i] - 16 * f_values[i - 1] + 5 * f_values[i - 2]
            )
            if mostrar_passos:  # Detalhes do cálculo.
                print(
                    f"  w{i + 1} = w{i} + (h/12) * [23*f(t{i}, w{i}) - 16*f(t{i - 1}, w{i - 1}) + 5*f(t{i - 2}, w{i - 2})]"
                )
                print(
                    f"       = {formatar_numero(w[i])} + ({formatar_numero(h / 12)}) * [23*({formatar_numero(f_values[i])}) - 16*({formatar_numero(f_values[i - 1])}) + 5*({formatar_numero(f_values[i - 2])})]"
                )

        elif ordem == 4:  # Se for o método de 4ª ordem.
            # Correção: O sinal do coeficiente de f(ti-2, wi-2) é +37, conforme a fórmula padrão.
            # Fórmula: w[i+1] = w[i] + (h/24) * (55f[i] - 59f[i-1] + 37f[i-2] - 9f[i-3])
            w_novo = w[i] + (h / 24) * (
                55 * f_values[i]
                - 59 * f_values[i - 1]
                + 37 * f_values[i - 2]
                - 9 * f_values[i - 3]
            )
            if mostrar_passos:  # Detalhes do cálculo.
                print(
                    f"  w{i + 1} = w{i} + (h/24) * [55*f(t{i},w{i}) - 59*f(t{i - 1},w{i - 1}) + 37*f(t{i - 2},w{i - 2}) - 9*f(t{i - 3},w{i - 3})]"
                )
                print(
                    f"       = {formatar_numero(w[i])} + ({formatar_numero(h / 24)}) * [55*({formatar_numero(f_values[i])}) - 59*({formatar_numero(f_values[i - 1])}) + 37*({formatar_numero(f_values[i - 2])}) - 9*({formatar_numero(f_values[i - 3])})]"
                )

        w[i + 1] = w_novo  # Armazena o valor calculado na lista w.
        if mostrar_passos:  # Imprime o resultado final do passo.
            print(f"       = {formatar_numero(w_novo)}")
            print("-" * 60)

        # Calcula o próximo f(t,y) para a iteração seguinte se não for o último passo
        if i + 1 < N:
            novo_f_val = f(t[i + 1], w[i + 1])  # Calcula f(t_{i+1}, w_{i+1}).
            f_values.append(
                novo_f_val
            )  # Adiciona à lista de valores de f para uso futuro.
            if mostrar_passos:  # Mostra o valor de f calculado.
                print(
                    f"f(t{i + 1}, w{i + 1}) = f({formatar_numero(t[i + 1], 2)}, {formatar_numero(w[i + 1])}) = {formatar_numero(novo_f_val)}"
                )
                print("-" * 60)

    return list(zip(t, w))  # Retorna uma lista de tuplas (tempo, valor_aproximado).


def executar_e_comparar(nome_problema, f, y_exato, a, b, h, mostrar_passos=False):
    """
    Executa os métodos de Adams-Bashforth de ordens 2, 3 e 4 para um dado problema
    e imprime uma tabela de comparação.
    """
    N = int((b - a) / h)  # Calcula o número total de passos.
    pontos_t = [a + i * h for i in range(N + 1)]  # Gera a lista de pontos de tempo.

    print("\n" + "=" * 100)  # Imprime separador grande.
    print(f"PROBLEMA: {nome_problema}")  # Imprime o nome do problema.
    print(f"Intervalo: [{a}, {b}], h = {h}, N = {N}")  # Imprime parâmetros.
    print("=" * 100)  # Separador.

    for ordem in [2, 3, 4]:  # Loop para testar ordens 2, 3 e 4.
        print(
            f"\n--- Método de Adams-Bashforth de {ordem} Passos ---"
        )  # Título da seção.

        # Gerar valores iniciais exatos (necessários para iniciar o método multistep)
        w_iniciais = [
            y_exato(t) for t in pontos_t[:ordem]
        ]  # Calcula valores exatos iniciais.
        print("Valores Iniciais (Exatos):")
        for i, val in enumerate(w_iniciais):  # Imprime os valores iniciais.
            print(
                f"  w{i} = y({formatar_numero(pontos_t[i], 1)}) = {formatar_numero(val)}"
            )

        # Executar o método
        resultados = adams_bashforth_explicito(
            f, a, b, N, w_iniciais, ordem, mostrar_passos=mostrar_passos
        )  # Chama a função principal.

        if mostrar_passos:
            print("\n--- Tabela de Resumo Final ---")

        # Imprimir tabela de resultados
        print("\n" + "-" * 70)  # Linha da tabela.
        print(
            f"{'i':>3} {'t_i':>12} {'w_i (Aprox)':>16} {'y(t_i) (Exata)':>16} {'|Erro|':>16}"
        )  # Cabeçalho da tabela.
        print("-" * 70)  # Linha da tabela.
        for i, (t, w) in enumerate(resultados):  # Loop pelos resultados.
            valor_exato = y_exato(t)  # Calcula valor exato.
            erro = abs(valor_exato - w)  # Calcula erro absoluto.
            print(
                f"{i:>3} {formatar_numero(t, 2):>12} {formatar_numero(w):>16} {formatar_numero(valor_exato):>16} {formatar_numero(erro):>16}"
            )  # Imprime linha de dados.
        print("-" * 70)  # Linha final.


if __name__ == "__main__":
    # --- Problema a) ---
    def f_a(t, y):
        """Define a EDO para o problema a: y' = te^(3t) - 2y"""
        return t * math.exp(3 * t) - 2 * y

    def y_exato_a(t):
        """Define a solução exata para o problema a."""
        return (
            (1 / 5) * t * math.exp(3 * t)
            - (1 / 25) * math.exp(3 * t)
            + (1 / 25) * math.exp(-2 * t)
        )

    executar_e_comparar(
        nome_problema="a) y' = te^(3t) - 2y, y(0)=0",
        f=f_a,
        y_exato=y_exato_a,
        a=0.0,
        b=1.0,
        h=0.2,
        mostrar_passos=True,
    )

    # --- Problema b) ---
    def f_b(t, y):
        """Define a EDO para o problema b: y' = 1 + (t-y)^2"""
        return 1 + (t - y) ** 2

    def y_exato_b(t):
        """Define a solução exata para o problema b."""
        return t + 1 / (1 - t)

    executar_e_comparar(
        nome_problema="b) y' = 1 + (t-y)², y(2)=1",
        f=f_b,
        y_exato=y_exato_b,
        a=2.0,
        b=3.0,
        h=0.2,
        mostrar_passos=True,
    )

    # --- Problema c) ---
    def f_c(t, y):
        """Define a EDO para o problema c: y' = 1 + y/t"""
        return 1 + y / t

    def y_exato_c(t):
        """Define a solução exata para o problema c."""
        return t * math.log(t) + 2 * t

    executar_e_comparar(
        nome_problema="c) y' = 1 + y/t, y(1)=2",
        f=f_c,
        y_exato=y_exato_c,
        a=1.0,
        b=2.0,
        h=0.2,
        mostrar_passos=True,
    )
