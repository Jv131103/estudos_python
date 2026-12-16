def maior_periodo_lentidao(tempos, limite):
    sequencia_atual = 0
    maior_sequencia = 0
    inicio_atual = 0
    melhor_inicio = -1  # -1 = nenhum período de lentidão

    for idx, tempo in enumerate(tempos):
        if tempo > limite:
            if sequencia_atual == 0:
                inicio_atual = idx  # começa uma nova sequência
            sequencia_atual += 1

            if sequencia_atual > maior_sequencia:
                maior_sequencia = sequencia_atual
                melhor_inicio = inicio_atual
        else:
            sequencia_atual = 0  # sequência quebrada

    if melhor_inicio < 0:
        melhor_inicio = None

    return melhor_inicio, maior_sequencia


print(maior_periodo_lentidao(
    [320, 390, 150, 420, 430, 450, 180], 300
))
print(maior_periodo_lentidao(
    [350, 120, 410, 420, 430], 300
))
print(maior_periodo_lentidao(
    [350, 370, 100, 410, 430], 300
))
print(maior_periodo_lentidao(
    [100, 200, 300], 300
))
print(maior_periodo_lentidao(
    [400, 500, 600], 300
))
print(maior_periodo_lentidao([], 300))
print(maior_periodo_lentidao(
    [100, 450, 200], 300
))
