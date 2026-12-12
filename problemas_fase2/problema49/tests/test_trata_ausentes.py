# test_ausentes.py
import pytest
from src.trata_ausentes import (ajustar_media_ausentes, contar_ausentes,
                                preencher_ausentes, remover_ausentes)

# ---------- contar_ausentes ----------


def test_contar_ausentes():
    assert contar_ausentes([30, 32, None, 35, 37, None, 40]) == 2


def test_contar_ausentes_nenhum():
    assert contar_ausentes([10, 20, 30]) == 0


def test_contar_ausentes_todos():
    assert contar_ausentes([None, None, None]) == 3


def test_contar_ausentes_zero_nao_e_ausente():
    assert contar_ausentes([0, None, 0]) == 1


def test_contar_ausentes_lista_vazia():
    assert contar_ausentes([]) == 0


# ---------- remover_ausentes ----------

def test_remover_ausentes():
    assert remover_ausentes([30, 32, None, 35, 37, None, 40]) == [30, 32, 35, 37, 40]


def test_remover_ausentes_mantem_zeros():
    assert remover_ausentes([0, None, 10, 0]) == [0, 10, 0]


def test_remover_ausentes_todos_ausentes():
    assert remover_ausentes([None, None]) == []


def test_remover_ausentes_lista_vazia():
    assert remover_ausentes([]) == []


def test_remover_ausentes_nao_altera_original():
    original = [1, None, 2]
    remover_ausentes(original)
    assert original == [1, None, 2]


# ---------- ajustar_media_ausentes ----------

def test_ajustar_media_ausentes():
    assert ajustar_media_ausentes([30, 32, None, 36, 38, None, 40]) == pytest.approx(35.2)


def test_ajustar_media_ausentes_simples():
    assert ajustar_media_ausentes([10, None, 20, 30]) == pytest.approx(20.0)


def test_ajustar_media_ausentes_com_zero():
    assert ajustar_media_ausentes([0, None, 10]) == pytest.approx(5.0)


def test_ajustar_media_ausentes_sem_ausentes():
    assert ajustar_media_ausentes([10, 20, 30]) == pytest.approx(20.0)


def test_ajustar_media_ausentes_so_ausentes():
    with pytest.raises(ValueError):
        ajustar_media_ausentes([None, None])


def test_ajustar_media_ausentes_lista_vazia():
    with pytest.raises(ValueError):
        ajustar_media_ausentes([])


# ---------- preencher_ausentes ----------

def test_preencher_ausentes():
    assert preencher_ausentes([31, None, 39, None], 35.2) == [31, 35.2, 39, 35.2]


def test_preencher_ausentes_mantem_zero():
    assert preencher_ausentes([0, None, 10], 5.0) == [0, 5.0, 10]


def test_preencher_ausentes_todos_ausentes():
    assert preencher_ausentes([None, None], 30) == [30, 30]


def test_preencher_ausentes_lista_vazia():
    assert preencher_ausentes([], 30) == []


def test_preencher_ausentes_nao_altera_original():
    original = [1, None]
    preencher_ausentes(original, 5)
    assert original == [1, None]


# ---------- fit / transform (fluxo completo) ----------

def test_fluxo_fit_transform():
    dados_treino = [30, 32, None, 36, 38, None, 40]
    dados_teste = [31, None, 39, None]

    media_treino = ajustar_media_ausentes(dados_treino)
    preenchidos = preencher_ausentes(dados_teste, media_treino)

    assert contar_ausentes(dados_treino) == 2
    assert contar_ausentes(dados_teste) == 2
    assert media_treino == pytest.approx(35.2)
    assert preenchidos == pytest.approx([31, 35.2, 39, 35.2])
    assert contar_ausentes(preenchidos) == 0


def test_fluxo_usa_media_do_treino_e_nao_do_teste():
    # A média vem só do treino: o teste não pode influenciar o valor de preenchimento
    media_treino = ajustar_media_ausentes([10, 20, None])
    preenchidos = preencher_ausentes([1000, None], media_treino)
    assert preenchidos == [1000, 15.0]
