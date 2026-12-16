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


# Técnica de tratar nulos por coluna
# Contagem
def contar_ausentes_por_coluna(registros):
    esperado = {'cpu', 'temperatura'}

    for d in registros:
        if d.keys() != esperado:
            raise KeyError("Esperado apenas as chaves 'cpu' e 'temperatura'")

    contador = {"cpu": 0, "temperatura": 0}

    for registro in registros:
        for chave, valor in registro.items():
            if valor is None:
                contador[chave] += 1

    return contador


# ajustar média por coluna
def ajustar_media_cpu(registros_treino):
    valores_cpu = []
    for resgistro in registros_treino:
        valores_cpu.append(resgistro['cpu'])

    return ajustar_media_ausentes(valores_cpu)


# preencher média cpu por coluna
def preencher_cpu_ausente(registros, media_cpu):
    lista = []

    for registro in registros:
        copia = registro.copy()
        if copia["cpu"] is None:
            copia['cpu'] = media_cpu

        lista.append(copia)

    return lista


# Selecionar registros com temperatura conhecida
def selecionar_registros_rotulados(registros):
    resultados = []

    for registro in registros:
        if registro["temperatura"] is not None:
            copia = registro.copy()
            resultados.append(copia)

    return resultados


def converter_para_pares(registros):
    pares = []

    for registro in registros:
        cpu, temperatura = registro["cpu"], registro["temperatura"]

        if cpu is None or temperatura is None:
            raise ValueError(f"Existe nulo: {cpu=} | {temperatura=}")

        pares.append((cpu, temperatura))

    return pares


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

    dados = [
        {"cpu": 20, "temperatura": 30},
        {"cpu": 40, "temperatura": None},
        {"cpu": None, "temperatura": 38},
        {"cpu": 80, "temperatura": 45}
    ]

    resultado = contar_ausentes_por_coluna(dados)

    assert resultado == {"cpu": 1, "temperatura": 1}

    dados_treino = [
        {"cpu": 20, "temperatura": 34},
        {"cpu": None, "temperatura": 38},
        {"cpu": 60, "temperatura": 46}
    ]

    media_cpu = ajustar_media_cpu(dados_treino)

    assert media_cpu == 40.0

    dados_teste = [
        {"cpu": 30, "temperatura": 35},
        {"cpu": None, "temperatura": 38},
        {"cpu": 70, "temperatura": None}
    ]

    resultado = preencher_cpu_ausente(dados_teste, 40.0)

    assert resultado == [
        {"cpu": 30, "temperatura": 35},
        {"cpu": 40.0, "temperatura": 38},
        {"cpu": 70, "temperatura": None}
    ]

    assert dados_teste[1]["cpu"] is None

    dados_treino = [
        {"cpu": 20, "temperatura": 34},
        {"cpu": None, "temperatura": 38},
        {"cpu": 60, "temperatura": 46}
    ]

    dados_teste = [
        {"cpu": 90, "temperatura": 48},
        {"cpu": None, "temperatura": 42},
        {"cpu": 100, "temperatura": None}
    ]

    media_cpu = ajustar_media_cpu(dados_treino)
    dados_cpu_preenchidos = preencher_cpu_ausente(dados_teste, media_cpu)

    assert media_cpu == 40.0

    assert dados_cpu_preenchidos == [
        {"cpu": 90, "temperatura": 48},
        {"cpu": 40.0, "temperatura": 42},
        {"cpu": 100, "temperatura": None}
    ]

    assert dados_teste[1]["cpu"] is None
    assert dados_teste[2]["temperatura"] is None

    dados = [
        {"cpu": 20, "temperatura": 34},
        {"cpu": 40, "temperatura": None},
        {"cpu": None, "temperatura": 46},
        {"cpu": 80, "temperatura": 50}
    ]

    resultado = selecionar_registros_rotulados(dados)

    assert resultado == [
        {"cpu": 20, "temperatura": 34},
        {"cpu": None, "temperatura": 46},
        {"cpu": 80, "temperatura": 50}
    ]

    assert len(dados) == 4

    dados_preparados = [
        {"cpu": 20, "temperatura": 34},
        {"cpu": 40.0, "temperatura": 38},
        {"cpu": 60, "temperatura": 46}
    ]

    resultado = converter_para_pares(dados_preparados)

    assert resultado == [
        (20, 34),
        (40.0, 38),
        (60, 46)
    ]

    with pytest.raises(ValueError):
        converter_para_pares([
            {"cpu": None, "temperatura": 38}
        ])

    dados_treino = [
        {"cpu": 20, "temperatura": 34},
        {"cpu": None, "temperatura": 38},
        {"cpu": 60, "temperatura": 46},
        {"cpu": 80, "temperatura": None}
    ]

    dados_teste = [
        {"cpu": 90, "temperatura": 48},
        {"cpu": None, "temperatura": 42},
        {"cpu": 100, "temperatura": None}
    ]

    treino_rotulado = selecionar_registros_rotulados(dados_treino)
    teste_rotulado = selecionar_registros_rotulados(dados_teste)

    media_cpu = ajustar_media_cpu(treino_rotulado)

    treino_rotulado_tabelado = preencher_cpu_ausente(treino_rotulado, media_cpu)
    teste_rotulado_tabelado = preencher_cpu_ausente(teste_rotulado, media_cpu)

    pares_treino = converter_para_pares(treino_rotulado_tabelado)
    pares_teste = converter_para_pares(teste_rotulado_tabelado)

    assert media_cpu == 40.0

    assert pares_treino == [
        (20, 34),
        (40.0, 38),
        (60, 46)
    ]

    assert pares_teste == [
        (90, 48),
        (40.0, 42)
    ]
