import copy
from collections import Counter

import pytest
from src.separacao import separar_dados, separar_dados_embaralhados

TAMANHOS = [0, 1, 2, 3, 5, 10, 17, 99, 100, 101, 103, 1000, 9999]

DADOS_TUPLAS = [
    (8, 21), (2, 8), (15, 35), (5, 15), (11, 28),
    (1, 6), (18, 43), (4, 12), (13, 31), (7, 19),
]


# ---------- separar_dados (sem embaralhar) ----------

@pytest.mark.parametrize("n, esperado", [
    (100, (60, 20, 20)),
    (10, (6, 2, 2)),
    (103, (62, 21, 20)),
])
def test_tamanhos_exatos(n, esperado):
    p1, p2, p3 = separar_dados(range(n))
    assert (len(p1), len(p2), len(p3)) == esperado


@pytest.mark.parametrize("n", TAMANHOS)
def test_soma_dos_tamanhos_e_n(n):
    p1, p2, p3 = separar_dados(range(n))
    assert len(p1) + len(p2) + len(p3) == n


@pytest.mark.parametrize("n", TAMANHOS)
def test_nenhum_item_perdido_ou_duplicado(n):
    original = list(range(n))
    p1, p2, p3 = separar_dados(original)
    assert sorted(p1 + p2 + p3) == original


@pytest.mark.parametrize("n", TAMANHOS)
def test_partes_sem_sobreposicao(n):
    p1, p2, p3 = separar_dados(range(n))
    assert not set(p1) & set(p2)
    assert not set(p1) & set(p3)
    assert not set(p2) & set(p3)


@pytest.mark.parametrize("n", TAMANHOS)
def test_proporcoes_dentro_da_tolerancia(n):
    p1, p2, p3 = separar_dados(range(n))
    assert abs(len(p1) - 0.6 * n) <= 0.5
    assert abs(len(p2) - 0.2 * n) <= 0.5
    assert abs(len(p3) - 0.2 * n) <= 1.0  # absorve os dois arredondamentos


def test_valores_repetidos_sao_preservados():
    dados = [1, 1, 1, 2, 2, 3, 3, 3, 3, 4]
    p1, p2, p3 = separar_dados(dados)
    assert Counter(p1 + p2 + p3) == Counter(dados)


def test_mesma_entrada_gera_mesmo_resultado():
    assert separar_dados(range(100)) == separar_dados(range(100))


def test_separar_dados_preserva_a_ordem():
    p1, p2, p3 = separar_dados(DADOS_TUPLAS)
    assert p1 + p2 + p3 == DADOS_TUPLAS


def test_separar_dados_tuplas_tamanhos():
    p1, p2, p3 = separar_dados(DADOS_TUPLAS)
    assert (len(p1), len(p2), len(p3)) == (6, 2, 2)


def test_separar_dados_nao_altera_a_lista_original():
    copia = copy.deepcopy(DADOS_TUPLAS)
    separar_dados(DADOS_TUPLAS)
    assert DADOS_TUPLAS == copia


# ---------- separar_dados_embaralhados ----------

@pytest.mark.parametrize("n", TAMANHOS)
def test_embaralhados_tamanhos_somam_n(n):
    p1, p2, p3 = separar_dados_embaralhados(range(n), seed=1)
    assert len(p1) + len(p2) + len(p3) == n


@pytest.mark.parametrize("n", TAMANHOS)
def test_embaralhados_nenhum_item_perdido_ou_duplicado(n):
    original = list(range(n))
    p1, p2, p3 = separar_dados_embaralhados(original, seed=1)
    assert sorted(p1 + p2 + p3) == original


@pytest.mark.parametrize("n", TAMANHOS)
def test_embaralhados_partes_sem_sobreposicao(n):
    p1, p2, p3 = separar_dados_embaralhados(range(n), seed=1)
    assert not set(p1) & set(p2)
    assert not set(p1) & set(p3)
    assert not set(p2) & set(p3)


def test_embaralhados_tamanhos_batem_com_separar_dados():
    for n in (10, 103):
        sem = separar_dados(range(n))
        com = separar_dados_embaralhados(range(n), seed=1)
        assert [len(p) for p in sem] == [len(p) for p in com]


def test_embaralhados_valores_repetidos_sao_preservados():
    dados = [1, 1, 1, 2, 2, 3, 3, 3, 3, 4]
    p1, p2, p3 = separar_dados_embaralhados(dados, seed=1)
    assert Counter(p1 + p2 + p3) == Counter(dados)


def test_embaralhados_mesma_seed_gera_mesmo_resultado():
    a = separar_dados_embaralhados(range(100), seed=42)
    b = separar_dados_embaralhados(range(100), seed=42)
    assert a == b


def test_embaralhados_seeds_diferentes_geram_resultados_diferentes():
    a = separar_dados_embaralhados(range(100), seed=1)
    b = separar_dados_embaralhados(range(100), seed=2)
    assert a != b


def test_embaralhados_muda_a_ordem():
    p1, p2, p3 = separar_dados_embaralhados(DADOS_TUPLAS, seed=1)
    assert p1 + p2 + p3 != DADOS_TUPLAS
    assert sorted(p1 + p2 + p3) == sorted(DADOS_TUPLAS)


def test_embaralhados_nao_altera_a_lista_original():
    copia = copy.deepcopy(DADOS_TUPLAS)
    separar_dados_embaralhados(DADOS_TUPLAS, seed=1)
    assert DADOS_TUPLAS == copia


def test_embaralhados_aceita_range():
    p1, p2, p3 = separar_dados_embaralhados(range(100), seed=42)
    assert (len(p1), len(p2), len(p3)) == (60, 20, 20)
