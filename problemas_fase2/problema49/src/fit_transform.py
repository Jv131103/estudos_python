def ajustar_minmax(valores_treino):
    if not valores_treino:
        raise ValueError("É preciso conter itens dentro de valores_treino")

    menor = min(valores_treino)
    maior = max(valores_treino)

    if menor == maior:
        raise ValueError("Todos os valores são iguais")

    return menor, maior


def transformar_minmax(valores, menor, maior):
    if not valores:
        raise ValueError("É preciso conter itens dentro de valores")

    if menor > maior:
        raise ValueError("Valores invertidos em maior e menor")

    diferenca = maior - menor
    if menor == maior:
        raise ValueError("Todos os valores são iguais")

    resultados = []
    for valor in valores:
        normalizado = (valor - menor) / diferenca
        resultados.append(normalizado)

    return resultados


if __name__ == "__main__":
    dados_treino = [20, 30, 40, 50]
    dados_teste = [25, 45, 60]

    menor, maior = ajustar_minmax(dados_treino)

    assert menor == 20
    assert maior == 50

    resultado = transformar_minmax(dados_teste, menor, maior)

    assert resultado == [1 / 6, 5 / 6, 4 / 3]
