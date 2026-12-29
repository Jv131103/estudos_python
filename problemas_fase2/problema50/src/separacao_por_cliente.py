try:
    from src.detectar_clientes import detectar_clientes_compartilhados
    from src.separacao import separar_dados_embaralhados
except (ImportError, ImportWarning):
    from detectar_clientes import detectar_clientes_compartilhados
    from separacao import separar_dados_embaralhados


def separar_por_cliente(registros, seed):
    lista_ids = []

    for registro in registros:
        if registro["cliente_id"] not in lista_ids:
            lista_ids.append(registro["cliente_id"])

    t, v, te = separar_dados_embaralhados(lista_ids, seed)
    t, v, te = set(t), set(v), set(te)

    reg_t = []
    reg_v = []
    reg_te = []

    for registro in registros:
        copia = registro.copy()
        client_id = copia['cliente_id']
        if client_id in t:
            reg_t.append(copia)
        elif client_id in v:
            reg_v.append(copia)
        else:
            reg_te.append(copia)

    return reg_t, reg_v, reg_te


if __name__ == "__main__":
    dados = [
        {"cliente_id": 1, "distancia": 10, "tempo": 25},
        {"cliente_id": 1, "distancia": 15, "tempo": 35},
        {"cliente_id": 2, "distancia": 20, "tempo": 40},
        {"cliente_id": 2, "distancia": 25, "tempo": 45},
        {"cliente_id": 3, "distancia": 30, "tempo": 55},
        {"cliente_id": 3, "distancia": 35, "tempo": 60},
        {"cliente_id": 4, "distancia": 40, "tempo": 70},
        {"cliente_id": 4, "distancia": 45, "tempo": 75},
        {"cliente_id": 5, "distancia": 50, "tempo": 85},
        {"cliente_id": 5, "distancia": 55, "tempo": 90},
    ]
    treino, validacao, teste = separar_por_cliente(dados, seed=42)

    # Nenhuma entrega foi perdida
    assert len(treino) + len(validacao) + len(teste) == 10

    # Os clientes não aparecem em conjuntos diferentes
    assert detectar_clientes_compartilhados(
        treino, validacao, teste
    ) is False

    # Os clientes foram distribuídos nas proporções esperadas
    assert len({r["cliente_id"] for r in treino}) == 3
    assert len({r["cliente_id"] for r in validacao}) == 1
    assert len({r["cliente_id"] for r in teste}) == 1
