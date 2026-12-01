def ajustar_zscore(valores_treino):
    if not valores_treino:
        raise ValueError("valores_treino não pode ser vazio")

    media = sum(valores_treino) / len(valores_treino)

    soma = 0
    for valor in valores_treino:
        soma += (valor - media)**2

    variancia = soma / len(valores_treino)

    desvio_padrao = variancia**0.5

    if desvio_padrao == 0:
        raise ValueError("Retorno do desvio padrão foi 0")

    return media, desvio_padrao


def transformar_zscore(valores, media, desvio_padrao):
    if not valores:
        raise ValueError("valores não pode ser vazio")

    if desvio_padrao <= 0:
        raise ValueError("Desvio padrão não foi maior que zero")

    resultados = []

    for valor in valores:
        resultados.append((valor - media) / desvio_padrao)

    return resultados


if __name__ == '__main__':
    import pytest

    media, desvio = ajustar_zscore([20, 30, 40])

    assert media == 30
    assert desvio == 8.16496580927726

    dados_treino = [20, 30, 40]
    dados_teste = [25, 35, 50]

    media, desvio = ajustar_zscore(dados_treino)

    resultado = transformar_zscore(
        dados_teste,
        media,
        desvio
    )

    assert resultado == pytest.approx([
        -0.6123724356957945,
        0.6123724356957945,
        2.449489742783178
    ])
