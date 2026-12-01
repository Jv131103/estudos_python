def normalizar_minmax(valores):
    if not valores:
        raise ValueError("É preciso conter itens dentro de valores")

    menor = min(valores)
    maior = max(valores)

    dif_max_min = maior - menor

    if dif_max_min == 0:
        raise ValueError("Todos os valores são iguais")

    resultados = []
    for valor in valores:
        normalizado = (valor - menor) / dif_max_min
        resultados.append(normalizado)

    return resultados


if __name__ == "__main__":
    valores = [20, 30, 40, 50, 60]

    resultado = normalizar_minmax(valores)

    assert resultado == [0.0, 0.25, 0.5, 0.75, 1.0]
    assert normalizar_minmax([20, 30, 40]) == [0.0, 0.5, 1.0]

    assert normalizar_minmax([5, 10, 15, 20]) == [
        0.0, 1 / 3, 2 / 3, 1.0
    ]
