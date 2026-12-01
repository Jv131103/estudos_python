def melhor_periodo(vendas, tamanho):
    soma_atual = sum(vendas[:tamanho])
    maior_soma = soma_atual
    melhor_indice = 0

    for i in range(tamanho, len(vendas)):
        soma_atual = soma_atual - vendas[i - tamanho] + vendas[i]
        if soma_atual > maior_soma:
            maior_soma = soma_atual
            melhor_indice = i - tamanho + 1

    return melhor_indice, maior_soma


print(melhor_periodo([6, 2, 9, 3, 7], 3))
print(melhor_periodo([3, 8, 2, 10, 5], 2))
print(melhor_periodo([4, 4, 4, 4], 2))
print(melhor_periodo([3, 9, 2], 1))
print(melhor_periodo([2, 3, 4], 3))
