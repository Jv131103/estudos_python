def contar_ausentes(valores):
    cont = 0
    for elemento in valores:
        if elemento is None:
            cont += 1

    return cont


# primeira estratégia de tratamento de ausentes: remoção de valores ausentes.
def remover_ausentes(valores):
    resultados = []

    for elemento in valores:
        if elemento is not None:
            resultados.append(elemento)

    return resultados


# segunda estratégia de tratamento: substituir os valores ausentes pela média dos valores conhecidos.
# Isso é chamado de imputação pela média.
def ajustar_media_ausentes(valores_treino):
    soma = 0
    qtd = 0
    for valor in valores_treino:
        if valor is not None:
            soma += valor
            qtd += 1

    if qtd == 0:
        raise ValueError("Quantidade resultou em zero, assim não sendo possível realizar a média")

    return soma / qtd


def preencher_ausentes(valores, media):
    lista = []
    for valor in valores:
        if valor is None:
            lista.append(media)
        else:
            lista.append(valor)

    return lista


if __name__ == "__main__":
    import pytest

    assert contar_ausentes(
        [30, 32, None, 35, 37, None, 40]
    ) == 2

    assert contar_ausentes(
        [10, 20, 30]
    ) == 0

    assert contar_ausentes(
        [None, None, None]
    ) == 3

    assert contar_ausentes(
        [0, None, 0]
    ) == 1

    assert remover_ausentes(
        [30, 32, None, 35, 37, None, 40]
    ) == [30, 32, 35, 37, 40]

    assert remover_ausentes(
        [0, None, 10, 0]
    ) == [0, 10, 0]

    assert remover_ausentes(
        [None, None]
    ) == []

    assert remover_ausentes(
        []
    ) == []

    assert ajustar_media_ausentes(
        [30, 32, None, 36, 38, None, 40]
    ) == 35.2

    assert ajustar_media_ausentes(
        [10, None, 20, 30]
    ) == 20.0

    assert ajustar_media_ausentes(
        [0, None, 10]
    ) == 5.0

    with pytest.raises(ValueError):
        ajustar_media_ausentes([None, None])

    with pytest.raises(ValueError):
        ajustar_media_ausentes([])

    assert preencher_ausentes(
        [31, None, 39, None], 35.2
    ) == [31, 35.2, 39, 35.2]

    assert preencher_ausentes(
        [0, None, 10], 5.0
    ) == [0, 5.0, 10]

    assert preencher_ausentes(
        [None, None], 30
    ) == [30, 30]

    assert preencher_ausentes(
        [], 30
    ) == []

    # FIT - ajustar_media_ausentes(), TRANSFORM - preencher_ausentes()
    dados_treino = [30, 32, None, 36, 38, None, 40]
    dados_teste = [31, None, 39, None]

    quantidade_ausentes_treino = contar_ausentes(dados_treino)
    quantidade_ausentes_teste = contar_ausentes(dados_teste)

    media_treino = ajustar_media_ausentes(dados_treino)

    dados_teste_preenchidos = preencher_ausentes(dados_teste, media_treino)

    assert quantidade_ausentes_treino == 2
    assert quantidade_ausentes_teste == 2

    assert media_treino == 35.2

    assert dados_teste_preenchidos == [
        31, 35.2, 39, 35.2
    ]
