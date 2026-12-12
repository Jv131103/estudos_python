def pico_requisicoes(requisicoes, tamanho):
    soma_atual = 0

    # Primeira Janela sem SUM()
    for i in range(tamanho):
        soma_atual += requisicoes[i]

    maior_soma_requisicao = soma_atual
    maior_indice_requisicao = 0

    # Fazendo a Janela
    for i in range(tamanho, len(requisicoes)):
        soma_atual = soma_atual - requisicoes[i - tamanho] + requisicoes[i]
        if soma_atual > maior_soma_requisicao:
            maior_soma_requisicao = soma_atual
            maior_indice_requisicao = i - tamanho + 1

    return maior_indice_requisicao, maior_soma_requisicao


print(pico_requisicoes([4, 8, 3, 6, 2], 3))
print(pico_requisicoes([5, 2, 7, 1], 2))
print(pico_requisicoes([4, 4, 4, 4], 2))
print(pico_requisicoes([3, 9, 2], 1))
print(pico_requisicoes([2, 3, 4], 3))
