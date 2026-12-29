import copy
import random


def separar_dados(dados):
    qtd_elementos = len(dados)

    n1 = round(0.6 * qtd_elementos)
    n2 = round(0.2 * qtd_elementos)

    treinamento = dados[:n1]
    validacao = dados[n1: n1 + n2]
    testes = dados[n1 + n2:]

    return treinamento, validacao, testes


def separar_dados_embaralhados(dados, seed):
    dados = list(dados)
    random.Random(seed).shuffle(dados)
    return separar_dados(dados)


if __name__ == "__main__":
    dados = [
        (8, 21),
        (2, 8),
        (15, 35),
        (5, 15),
        (11, 28),
        (1, 6),
        (18, 43),
        (4, 12),
        (13, 31),
        (7, 19)
    ]

    treino, validacao, teste = separar_dados(dados)

    assert len(treino) == 6
    assert len(validacao) == 2
    assert len(teste) == 2

    assert treino + validacao + teste == dados

    assert treino is not dados
    assert validacao is not dados
    assert teste is not dados

    t, v, te = separar_dados(list(range(103)))
    assert (len(t), len(v), len(te)) == (62, 21, 20)

    assert separar_dados_embaralhados(range(100), seed=42) == \
           separar_dados_embaralhados(range(100), seed=42)

    copia = copy.deepcopy(dados)
    t, v, te = separar_dados_embaralhados(dados, seed=1)
    assert dados == copia
    assert t + v + te != dados
    assert sorted(t + v + te) == sorted(dados)
