try:
    from calcular_limites_iqr import calcular_limites_iqr
except (ImportError, ImportWarning):
    from src.calcular_limites_iqr import calcular_limites_iqr


def identificar_outliers(valores):
    outliers = []

    inferior, superior = calcular_limites_iqr(valores)
    for valor in valores:
        if valor < inferior or valor > superior:
            outliers.append(valor)

    return outliers


if __name__ == "__main__":
    assert identificar_outliers(
        [20, 22, 24, 26, 28, 30, 32, 34, 300]
    ) == [300]

    assert identificar_outliers(
        [10, 20, 30, 40, 50, 60]
    ) == []

    assert identificar_outliers(
        [-100, 20, 22, 24, 26, 28, 30, 32, 34, 300]
    ) == [-100, 300]
