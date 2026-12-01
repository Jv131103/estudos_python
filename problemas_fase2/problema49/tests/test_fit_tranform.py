# test_minmax.py
import pytest
from src.fit_transform import ajustar_minmax, transformar_minmax


def test_ajustar_minmax():
    assert ajustar_minmax([20, 30, 40, 50]) == (20, 50)


def test_ajustar_minmax_lista_vazia():
    with pytest.raises(ValueError):
        ajustar_minmax([])


def test_ajustar_minmax_valores_iguais():
    with pytest.raises(ValueError):
        ajustar_minmax([5, 5, 5])


def test_transformar_minmax():
    resultado = transformar_minmax([25, 45, 60], 20, 50)
    assert resultado == pytest.approx([1 / 6, 5 / 6, 4 / 3])


def test_transformar_minmax_lista_vazia():
    with pytest.raises(ValueError):
        transformar_minmax([], 20, 50)


def test_transformar_minmax_menor_igual_maior():
    with pytest.raises(ValueError, match="Todos os valores são iguais"):
        transformar_minmax([20, 30, 40], 20, 20)


def test_transformar_minmax_valores_invertidos():
    with pytest.raises(ValueError, match="Valores invertidos"):
        transformar_minmax([20, 30, 40], 50, 20)
