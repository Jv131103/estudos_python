from src.detectar_sobreposicao import detectar_sobreposicao


def test_ha_sobreposicao():
    treino = [(10, 25), (20, 40)]
    validacao = [(30, 55)]
    teste = [(10, 25), (40, 70)]

    assert detectar_sobreposicao(treino, validacao, teste) is True


def test_nao_ha_sobreposicao():
    treino = [(10, 25), (20, 40)]
    validacao = [(30, 55)]
    teste = [(40, 70), (50, 85)]

    assert detectar_sobreposicao(treino, validacao, teste) is False


def test_repeticao_apenas_dentro_do_treino():
    treino = [(10, 25), (10, 25)]
    validacao = [(30, 55)]
    teste = [(40, 70)]

    assert detectar_sobreposicao(treino, validacao, teste) is False


def test_sobreposicao_entre_validacao_e_teste():
    treino = [(10, 25)]
    validacao = [(30, 55)]
    teste = [(30, 55)]

    assert detectar_sobreposicao(treino, validacao, teste) is True


def test_sobreposicao_entre_treino_e_validacao():
    treino = [(10, 25), (20, 40)]
    validacao = [(10, 25)]
    teste = [(40, 70)]

    assert detectar_sobreposicao(treino, validacao, teste) is True


def test_conjuntos_vazios():
    assert detectar_sobreposicao([], [], []) is False
