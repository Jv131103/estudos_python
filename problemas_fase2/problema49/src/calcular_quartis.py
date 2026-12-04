def mediana(lista):
    lista = sorted(lista)
    if len(lista) % 2 != 0:
        return lista[len(lista) // 2]
    else:
        meio = (lista[len(lista) // 2 - 1] + lista[len(lista) // 2]) / 2
        return meio


def calcular_quartis(valores):
    if len(valores) < 4:
        raise ValueError("Precisa existir pelo menos 4 valores")

    ordenado = sorted(valores)

    meio = len(ordenado) // 2
    if len(ordenado) % 2 != 0:
        ordenado.pop(meio)

    la_esq = ordenado[:meio]
    la_dir = ordenado[meio:]

    q1 = mediana(la_esq)
    q3 = mediana(la_dir)

    return q1, q3


if __name__ == "__main__":
    # Quantidade ímpar
    assert calcular_quartis(
        [20, 22, 24, 26, 28, 30, 32, 34, 300]
    ) == (23, 33)

    # Quantidade par
    assert calcular_quartis(
        [20, 22, 24, 26, 28, 30, 32, 34]
    ) == (23, 31)

    # Quantidade mínima
    assert calcular_quartis(
        [10, 20, 30, 40]
    ) == (15, 35)
