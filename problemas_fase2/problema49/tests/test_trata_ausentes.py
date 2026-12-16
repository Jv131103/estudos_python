# test_ausentes.py
import copy

import pytest
from src.trata_ausentes import (ajustar_media_ausentes, ajustar_media_cpu,
                                contar_ausentes, contar_ausentes_por_coluna,
                                converter_para_pares, preencher_ausentes,
                                preencher_cpu_ausente, remover_ausentes,
                                selecionar_registros_rotulados)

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


# --------------- Trata ausentes com dicionários ----------------
def test_contar_ausentes_dicionario():
    dados = [
        {"cpu": 20, "temperatura": 30},
        {"cpu": 40, "temperatura": None},
        {"cpu": None, "temperatura": 38},
        {"cpu": 80, "temperatura": 45}
    ]

    assert contar_ausentes_por_coluna(dados) == {"cpu": 1, "temperatura": 1}


def test_contar_sem_ausentes_dicionario():
    dados = [
        {"cpu": 20, "temperatura": 30},
        {"cpu": 40, "temperatura": 45},
        {"cpu": 35, "temperatura": 38},
        {"cpu": 80, "temperatura": 45}
    ]

    assert contar_ausentes_por_coluna(dados) == {"cpu": 0, "temperatura": 0}


def test_contar_ausentes_com_zero_dicionario():
    dados = [
        {"cpu": 0, "temperatura": 30},
        {"cpu": 40, "temperatura": None},
        {"cpu": None, "temperatura": 0},
        {"cpu": 0, "temperatura": 0}
    ]

    assert contar_ausentes_por_coluna(dados) == {"cpu": 1, "temperatura": 1}


def test_coluna_faltando():
    with pytest.raises(KeyError):
        contar_ausentes_por_coluna([{"cpu": 35}, {"cpu": 80}])


def test_coluna_adicional():
    with pytest.raises(KeyError):
        contar_ausentes_por_coluna(
            [
                {"cpu": 35, "temperatura": 30, "umidade": 0},
                {"cpu": 80, "temperatura": 90, "umidade": 0.34}
            ]
        )


# --------------- Média e preenchimento da CPU ----------------
def test_ajustar_media_cpu():
    registros = [
        {"cpu": 20, "temperatura": 30},
        {"cpu": None, "temperatura": 35},
        {"cpu": 60, "temperatura": 40},
    ]
    assert ajustar_media_cpu(registros) == pytest.approx(40.0)


def test_ajustar_media_cpu_preserva_zero():
    registros = [
        {"cpu": 0, "temperatura": 30},
        {"cpu": None, "temperatura": 35},
        {"cpu": 20, "temperatura": 40},
    ]
    assert ajustar_media_cpu(registros) == pytest.approx(10.0)


def test_ajustar_media_cpu_todas_ausentes():
    registros = [
        {"cpu": None, "temperatura": 30},
        {"cpu": None, "temperatura": 35},
    ]
    with pytest.raises(ValueError):
        ajustar_media_cpu(registros)


def test_preencher_cpu_ausente_so_substitui_none_e_preserva_temperatura():
    registros = [
        {"cpu": 30, "temperatura": 35},
        {"cpu": None, "temperatura": 38},
        {"cpu": 0, "temperatura": None},
        {"cpu": None, "temperatura": None},
    ]
    assert preencher_cpu_ausente(registros, 40.0) == [
        {"cpu": 30, "temperatura": 35},
        {"cpu": 40.0, "temperatura": 38},
        {"cpu": 0, "temperatura": None},
        {"cpu": 40.0, "temperatura": None},
    ]


def test_preencher_cpu_ausente_nao_altera_originais():
    original = [
        {"cpu": 30, "temperatura": 35},
        {"cpu": None, "temperatura": None},
    ]
    backup = copy.deepcopy(original)

    resultado = preencher_cpu_ausente(original, 40.0)

    assert original == backup
    assert resultado is not original
    assert resultado[1] is not original[1]


# --------------- Integração fit/transform ----------------
def test_fluxo_fit_transform_cpu():
    dados_treino = [
        {"cpu": 20, "temperatura": 34},
        {"cpu": None, "temperatura": 38},
        {"cpu": 60, "temperatura": 46},
    ]
    dados_teste = [
        {"cpu": 30, "temperatura": 35},
        {"cpu": None, "temperatura": 38},
        {"cpu": 70, "temperatura": None},
    ]

    media_cpu = ajustar_media_cpu(dados_treino)
    resultado = preencher_cpu_ausente(dados_teste, media_cpu)

    assert media_cpu == pytest.approx(40.0)
    assert resultado == [
        {"cpu": 30, "temperatura": 35},
        {"cpu": 40.0, "temperatura": 38},
        {"cpu": 70, "temperatura": None},
    ]
    assert dados_teste[1]["cpu"] is None


# --------------- Seleção de registros rotulados ----------------
def test_selecionar_descarta_temperatura_none_e_preserva_cpu_none():
    dados = [
        {"cpu": 20, "temperatura": 34},
        {"cpu": 40, "temperatura": None},
        {"cpu": None, "temperatura": 46},
        {"cpu": 80, "temperatura": 50},
    ]
    assert selecionar_registros_rotulados(dados) == [
        {"cpu": 20, "temperatura": 34},
        {"cpu": None, "temperatura": 46},
        {"cpu": 80, "temperatura": 50},
    ]


def test_selecionar_nao_altera_originais():
    original = [
        {"cpu": 20, "temperatura": 34},
        {"cpu": 40, "temperatura": None},
    ]
    backup = copy.deepcopy(original)

    resultado = selecionar_registros_rotulados(original)

    assert original == backup
    assert len(original) == 2
    assert resultado is not original
    assert resultado[0] is not original[0]


# --------------- Conversão para pares ----------------
def test_converter_para_pares():
    dados = [
        {"cpu": 20, "temperatura": 34},
        {"cpu": 40.0, "temperatura": 38},
        {"cpu": 60, "temperatura": 46},
    ]
    assert converter_para_pares(dados) == [(20, 34), (40.0, 38), (60, 46)]


def test_converter_para_pares_cpu_ausente():
    with pytest.raises(ValueError):
        converter_para_pares([{"cpu": None, "temperatura": 38}])


def test_converter_para_pares_temperatura_ausente():
    with pytest.raises(ValueError):
        converter_para_pares([{"cpu": 40, "temperatura": None}])


# --------------- Pipeline completo ----------------
def test_pipeline_completo():
    dados_treino = [
        {"cpu": 20, "temperatura": 34},
        {"cpu": None, "temperatura": 38},
        {"cpu": 60, "temperatura": 46},
        {"cpu": 80, "temperatura": None},
    ]
    dados_teste = [
        {"cpu": 90, "temperatura": 48},
        {"cpu": None, "temperatura": 42},
        {"cpu": 100, "temperatura": None},
    ]

    treino_rotulado = selecionar_registros_rotulados(dados_treino)
    teste_rotulado = selecionar_registros_rotulados(dados_teste)

    media_cpu = ajustar_media_cpu(treino_rotulado)

    treino_preenchido = preencher_cpu_ausente(treino_rotulado, media_cpu)
    teste_preenchido = preencher_cpu_ausente(teste_rotulado, media_cpu)

    pares_treino = converter_para_pares(treino_preenchido)
    pares_teste = converter_para_pares(teste_preenchido)

    assert media_cpu == pytest.approx(40.0)
    assert pares_treino == [(20, 34), (40.0, 38), (60, 46)]
    assert pares_teste == [(90, 48), (40.0, 42)]


# --------------- Independência do teste ----------------
def test_media_vem_so_do_treino():
    dados_treino = [
        {"cpu": 20, "temperatura": 34},
        {"cpu": None, "temperatura": 38},
        {"cpu": 60, "temperatura": 46},
    ]
    dados_teste = [
        {"cpu": 1000, "temperatura": 48},
        {"cpu": None, "temperatura": 42},
        {"cpu": 2000, "temperatura": 50},
    ]

    media_treino = ajustar_media_cpu(selecionar_registros_rotulados(dados_treino))
    media_teste = ajustar_media_cpu(selecionar_registros_rotulados(dados_teste))

    pares_teste = converter_para_pares(
        preencher_cpu_ausente(selecionar_registros_rotulados(dados_teste), media_treino)
    )

    assert media_treino == pytest.approx(40.0)
    assert media_teste == pytest.approx(1500.0)  # só para provar que seria diferente
    assert pares_teste == [(1000, 48), (40.0, 42), (2000, 50)]
    assert pares_teste[1][0] != media_teste
