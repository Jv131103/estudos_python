# test_zscore.py
import pytest
from src.ajustar_zscore import ajustar_zscore, transformar_zscore


def test_ajustar_zscore():
    media, desvio = ajustar_zscore([20, 30, 40])
    assert media == 30
    assert desvio == pytest.approx(8.16496580927726)


def test_ajustar_zscore_lista_vazia():
    with pytest.raises(ValueError, match="não pode ser vazio"):
        ajustar_zscore([])


def test_ajustar_zscore_desvio_zero():
    with pytest.raises(ValueError, match="desvio padrão foi 0"):
        ajustar_zscore([5, 5, 5])


def test_transformar_zscore():
    resultado = transformar_zscore([20, 30, 40], 30, 10)
    assert resultado == pytest.approx([-1, 0, 1])


def test_transformar_zscore_lista_vazia():
    with pytest.raises(ValueError, match="não pode ser vazio"):
        transformar_zscore([], 30, 10)


def test_transformar_zscore_desvio_zero():
    with pytest.raises(ValueError, match="maior que zero"):
        transformar_zscore([20, 30, 40], 30, 0)


def test_transformar_zscore_desvio_negativo():
    with pytest.raises(ValueError, match="maior que zero"):
        transformar_zscore([20, 30, 40], 30, -5)
