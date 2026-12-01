import pytest
from src.normalizar_minmax import normalizar_minmax


@pytest.mark.parametrize(
    "lista_valores,lista_final",
    [
        ([20, 30, 40, 50, 60], [0.0, 0.25, 0.5, 0.75, 1.0]),
        ([20, 30, 40], [0.0, 0.5, 1.0]),
        ([5, 10, 15, 20], [0.0, 1 / 3, 2 / 3, 1.0])
    ]
)
def test_devem_passar_no_minmax(lista_valores, lista_final):
    assert normalizar_minmax(lista_valores) == lista_final


def test_lista_vazia():
    with pytest.raises(ValueError):
        normalizar_minmax([])


def test_lista_com_valores_iguais():
    with pytest.raises(ValueError):
        normalizar_minmax([30, 30, 30])
