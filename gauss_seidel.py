import math


def format_number(num, decimals=8):
    """Formata número com um número específico de casas decimais."""
    return f"{num:.{decimals}f}"


def gauss_seidel(A, b, x0, max_iter, show_steps=False):
    """
    Implementação do método de Gauss-Seidel para resolver Ax = b.

    Args:
        A: Matriz de coeficientes (lista de listas).
        b: Vetor de termos independentes (lista).
        x0: Aproximação inicial (lista).
        max_iter: Número máximo de iterações.
        show_steps: Se True, mostra o passo a passo.

    Returns:
        O vetor solução x após max_iter iterações.
    """
    n = len(A)
    x = x0[:]  # Copia x0 para não modificar o original

    if show_steps:
        print(f"Iniciando Gauss-Seidel com x(0) = {x}")
        print("-" * 60)

    for k in range(1, max_iter + 1):
        x_old = x[
            :
        ]  # Salva os valores da iteração anterior para referência (embora GS use os valores recentes)

        if show_steps:
            print(f"Iteração k = {k}:")

        for i in range(n):
            # Soma dos termos já calculados na iteração atual (j < i)
            # Estes usam os valores mais recentes de x (que já foram atualizados nesta iteração)
            sum1 = sum(A[i][j] * x[j] for j in range(i))

            # Soma dos termos da iteração anterior (j > i)
            # Estes usam os valores de x ainda não atualizados nesta iteração (equivalente a x_old)
            sum2 = sum(A[i][j] * x[j] for j in range(i + 1, n))

            # Fórmula de Gauss-Seidel: x_i = (b_i - sum1 - sum2) / a_ii
            sigma = sum1 + sum2
            val_calculated = (b[i] - sigma) / A[i][i]

            # Atualiza o valor de x[i] imediatamente
            x[i] = val_calculated

            if show_steps:
                print(
                    f"  x_{i + 1}({k}) = (1/{A[i][i]}) * [{b[i]} - ({sum1:.5f} + {sum2:.5f})]"
                )
                print(f"          = {format_number(x[i])}")

        if show_steps:
            print(f"  Vetor x({k}) = [{', '.join(format_number(val) for val in x)}]")
            print("-" * 60)

    return x


if __name__ == "__main__":
    # --- Exercício 1a ---
    print("\n" + "=" * 60)
    print("Exercício 1a)")
    print("Sistema:")
    print("3x1 - x2 + x3    = 1")
    print("3x1 + 6x2 + 2x3  = 0")
    print("3x1 + 3x2 + 7x3  = 4")

    A_a = [[3, -1, 1], [3, 6, 2], [3, 3, 7]]
    b_a = [1, 0, 4]
    x0_a = [0.0, 0.0, 0.0]

    print("\nIterando até k = 3, partindo de x = (0, 0, 0)")
    gauss_seidel(A_a, b_a, x0_a, max_iter=3, show_steps=True)

    # --- Exercício 1b ---
    print("\n" + "=" * 60)
    print("Exercício 1b)")
    print("Sistema:")
    print("10x1 - x2        = 9")
    print("-x1 + 10x2 - 2x3 = 7")
    print("     - 2x2 + 10x3 = 6")

    A_b = [[10, -1, 0], [-1, 10, -2], [0, -2, 10]]
    b_b = [9, 7, 6]
    x0_b = [0.0, 0.0, 0.0]

    print("\nIterando até k = 3, partindo de x = (0, 0, 0)")
    gauss_seidel(A_b, b_b, x0_b, max_iter=3, show_steps=True)
