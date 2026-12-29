try:
    from src.detectar_sobreposicao import detectar_sobreposicao
except (ImportError, ImportWarning):
    from detectar_sobreposicao import detectar_sobreposicao


def detectar_clientes_compartilhados(treino, validacao, teste):
    conj1 = set()
    conj2 = set()
    conj3 = set()

    for dado_treino in treino:
        conj1.add(dado_treino['cliente_id'])

    for dado_validacao in validacao:
        conj2.add(dado_validacao['cliente_id'])

    for dado_teste in teste:
        conj3.add(dado_teste['cliente_id'])

    return detectar_sobreposicao(conj1, conj2, conj3)


if __name__ == "__main__":
    # Teste 1 — Mesmo cliente em treinamento e teste
    treino = [
        {"cliente_id": 1, "distancia": 10, "tempo": 25},
        {"cliente_id": 2, "distancia": 20, "tempo": 40}
    ]

    validacao = [
        {"cliente_id": 3, "distancia": 15, "tempo": 35}
    ]

    teste = [
        {"cliente_id": 1, "distancia": 50, "tempo": 90}
    ]

    assert detectar_clientes_compartilhados(
        treino, validacao, teste
    ) is True

    # Teste 2 — Todos os clientes são diferentes
    treino = [{"cliente_id": 1, "distancia": 10, "tempo": 25}]
    validacao = [{"cliente_id": 2, "distancia": 20, "tempo": 40}]
    teste = [{"cliente_id": 3, "distancia": 30, "tempo": 55}]

    assert detectar_clientes_compartilhados(
        treino, validacao, teste
    ) is False

    # Teste 3 — O mesmo cliente aparece duas vezes somente no treinamento
    treino = [
        {"cliente_id": 1, "distancia": 10, "tempo": 25},
        {"cliente_id": 1, "distancia": 20, "tempo": 40}
    ]

    validacao = [{"cliente_id": 2, "distancia": 30, "tempo": 55}]
    teste = [{"cliente_id": 3, "distancia": 40, "tempo": 70}]

    assert detectar_clientes_compartilhados(
        treino, validacao, teste
    ) is False
