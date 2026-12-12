import pytest
import src.identificar_outliers as modulo
from src.identificar_outliers import identificar_outliers


def test_um_outlier_superior():
    assert identificar_outliers([20, 22, 24, 26, 28, 30, 32, 34, 300]) == [300]


def test_sem_outliers():
    assert identificar_outliers([10, 20, 30, 40, 50, 60]) == []


def test_outliers_inferior_e_superior():
    valores = [-100, 20, 22, 24, 26, 28, 30, 32, 34, 300]
    assert identificar_outliers(valores) == [-100, 300]


def test_menos_de_4_valores():
    with pytest.raises(ValueError):
        identificar_outliers([1, 2, 3])


def test_mantem_ordem_original():
    valores = [300, 20, 22, 24, 26, 28, 30, 32, 34, -100]
    assert identificar_outliers(valores) == [300, -100]


def test_outlier_repetido_aparece_duas_vezes():
    valores = [20, 22, 24, 26, 28, 30, 32, 34, 300, 300]
    assert identificar_outliers(valores) == [300, 300]


def test_nao_altera_lista_original():
    original = [300, 20, 22, 24, 26, 28, 30, 32, 34]
    identificar_outliers(original)
    assert original == [300, 20, 22, 24, 26, 28, 30, 32, 34]


# Isola a função dos limites: não depende de como o IQR é calculado
def test_valores_nos_limites_nao_sao_outliers(monkeypatch):
    monkeypatch.setattr(modulo, "calcular_limites_iqr", lambda v: (10, 20))
    assert identificar_outliers([9, 10, 15, 20, 21]) == [9, 21]
