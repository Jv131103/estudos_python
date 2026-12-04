import pytest
from src.calcular_quartis import calcular_quartis, mediana


def test_mediana_quantidade_impar():
    assert mediana([3, 1, 2]) == 2


def test_mediana_quantidade_par():
    assert mediana([4, 1, 3, 2]) == 2.5


def test_mediana_um_elemento():
    assert mediana([5]) == 5


def test_quartis_quantidade_impar():
    assert calcular_quartis([20, 22, 24, 26, 28, 30, 32, 34, 300]) == (23, 33)


def test_quartis_quantidade_par():
    assert calcular_quartis([20, 22, 24, 26, 28, 30, 32, 34]) == (23, 31)


def test_quartis_quantidade_minima():
    assert calcular_quartis([10, 20, 30, 40]) == (15, 35)


def test_quartis_menos_de_4_valores():
    with pytest.raises(ValueError, match="pelo menos 4 valores"):
        calcular_quartis([1, 2, 3])


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ([1, 2], 1.5),
        ([-5, -1, -3], -3),
        ([7, 7, 7, 7], 7),
        ([1.5, 2.5, 3.5], 2.5),
        ([10, 1, 5, 3, 8], 5),  # fora de ordem
    ],
)
def test_mediana_casos_variados(entrada, esperado):
    assert mediana(entrada) == pytest.approx(esperado)


def test_mediana_lista_vazia_levanta_erro():
    # Documenta o comportamento atual: a função não valida lista vazia
    with pytest.raises(IndexError):
        mediana([])


def test_mediana_nao_altera_lista_original():
    original = [3, 1, 2]
    mediana(original)
    assert original == [3, 1, 2]


def test_quartis_entrada_desordenada():
    assert calcular_quartis([40, 10, 30, 20]) == (15, 35)


def test_quartis_nao_altera_lista_original():
    original = [30, 10, 20, 50, 40]
    calcular_quartis(original)
    assert original == [30, 10, 20, 50, 40]


def test_quartis_impar_descarta_valor_central():
    # [1, 2, 3, 4, 5] -> remove o 3 -> [1, 2] e [4, 5]
    assert calcular_quartis([1, 2, 3, 4, 5]) == (1.5, 4.5)


def test_quartis_outlier_nao_distorce():
    sem_outlier = calcular_quartis([20, 22, 24, 26, 28, 30, 32, 34, 36])
    com_outlier = calcular_quartis([20, 22, 24, 26, 28, 30, 32, 34, 300])
    assert sem_outlier[0] == com_outlier[0]  # Q1 igual


def test_quartis_valores_repetidos():
    assert calcular_quartis([5, 5, 5, 5]) == (5, 5)


def test_quartis_negativos_e_floats():
    q1, q3 = calcular_quartis([-4.0, -2.0, 2.0, 4.0])
    assert q1 == pytest.approx(-3.0)
    assert q3 == pytest.approx(3.0)


def test_quartis_aceita_tupla():
    assert calcular_quartis((10, 20, 30, 40)) == (15, 35)


def test_quartis_lista_vazia():
    with pytest.raises(ValueError, match="pelo menos 4 valores"):
        calcular_quartis([])


def test_quartis_q1_menor_ou_igual_q3():
    q1, q3 = calcular_quartis([9, 1, 7, 3, 5, 8, 2])
    assert q1 <= q3
