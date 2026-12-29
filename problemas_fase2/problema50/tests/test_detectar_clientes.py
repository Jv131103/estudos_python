import copy

from src.detectar_clientes import detectar_clientes_compartilhados


def test_cliente_compartilhado_entre_treino_e_teste():
    treino = [
        {"cliente_id": 1, "distancia": 10, "tempo": 25},
        {"cliente_id": 2, "distancia": 20, "tempo": 40},
    ]
    validacao = [{"cliente_id": 3, "distancia": 15, "tempo": 35}]
    teste = [{"cliente_id": 1, "distancia": 50, "tempo": 90}]

    assert detectar_clientes_compartilhados(treino, validacao, teste) is True


def test_clientes_distintos():
    treino = [{"cliente_id": 1, "distancia": 10, "tempo": 25}]
    validacao = [{"cliente_id": 2, "distancia": 20, "tempo": 40}]
    teste = [{"cliente_id": 3, "distancia": 30, "tempo": 55}]

    assert detectar_clientes_compartilhados(treino, validacao, teste) is False


def test_repeticao_apenas_dentro_do_treino():
    treino = [
        {"cliente_id": 1, "distancia": 10, "tempo": 25},
        {"cliente_id": 1, "distancia": 20, "tempo": 40},
    ]
    validacao = [{"cliente_id": 2, "distancia": 30, "tempo": 55}]
    teste = [{"cliente_id": 3, "distancia": 40, "tempo": 70}]

    assert detectar_clientes_compartilhados(treino, validacao, teste) is False


def test_sobreposicao_entre_validacao_e_teste():
    treino = [{"cliente_id": 1, "distancia": 10, "tempo": 25}]
    validacao = [{"cliente_id": 2, "distancia": 20, "tempo": 40}]
    teste = [{"cliente_id": 2, "distancia": 30, "tempo": 55}]

    assert detectar_clientes_compartilhados(treino, validacao, teste) is True


def test_conjuntos_vazios():
    assert detectar_clientes_compartilhados([], [], []) is False


def test_nao_modifica_os_registros_originais():
    treino = [{"cliente_id": 1, "distancia": 10, "tempo": 25}]
    validacao = [{"cliente_id": 2, "distancia": 20, "tempo": 40}]
    teste = [{"cliente_id": 1, "distancia": 30, "tempo": 55}]

    treino_original = copy.deepcopy(treino)
    validacao_original = copy.deepcopy(validacao)
    teste_original = copy.deepcopy(teste)

    detectar_clientes_compartilhados(treino, validacao, teste)

    assert treino == treino_original
    assert validacao == validacao_original
    assert teste == teste_original
