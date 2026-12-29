def detectar_sobreposicao(treino, validacao, teste):
    treino = set(treino)
    validacao = set(validacao)
    teste = set(teste)

    # & encontra os elementos compartilhados por dois conjuntos.
    # | reúne os resultados das três comparações.
    # bool() retorna True quando existe pelo menos uma sobreposição e False quando não existe.
    return bool((treino & validacao) | (treino & teste) | (validacao & teste))


if __name__ == "__main__":
    # Teste 1 — Há sobreposição
    treino = [(10, 25), (20, 40)]
    validacao = [(30, 55)]
    teste = [(10, 25), (40, 70)]

    assert detectar_sobreposicao(
        treino, validacao, teste
    ) is True

    # Teste 2 — Não há sobreposição
    treino = [(10, 25), (20, 40)]
    validacao = [(30, 55)]
    teste = [(40, 70), (50, 85)]

    assert detectar_sobreposicao(
        treino, validacao, teste
    ) is False

    # Teste 3 — Repetição somente dentro do treinamento
    treino = [(10, 25), (10, 25)]
    validacao = [(30, 55)]
    teste = [(40, 70)]

    assert detectar_sobreposicao(
        treino, validacao, teste
    ) is False
