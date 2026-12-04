try:
    from calcular_quartis import calcular_quartis
except (ImportError, ImportWarning):
    from src.calcular_quartis import calcular_quartis


def calcular_limites_iqr(valores):
    q1, q3 = calcular_quartis(valores)
    iqr = q3 - q1

    limite_inferior = q1 - 1.5 * iqr
    limite_superior = q3 + 1.5 * iqr

    return limite_inferior, limite_superior


if __name__ == "__main__":
    valores = [20, 22, 24, 26, 28, 30, 32, 34, 300]

    inferior, superior = calcular_limites_iqr(valores)

    assert inferior == 8
    assert superior == 48
