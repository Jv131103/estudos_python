def maior_aumento(precos):
    if not precos:
        return None, 0

    indice_inicial = None
    valor_do_aumento = 0

    anterior = precos[0]

    for idx, preco in enumerate(precos[1::]):
        variacao = preco - anterior
        if variacao > 0 and variacao > valor_do_aumento:
            indice_inicial = idx - 1
            valor_do_aumento = variacao

        anterior = preco

    return indice_inicial, valor_do_aumento


print(maior_aumento([20, 24, 22, 28]))
print(maior_aumento([10, 15, 18, 17]))
print(maior_aumento([30, 25, 20]))
print(maior_aumento([10, 15, 12, 17]))
print(maior_aumento([20, 20, 20]))
print(maior_aumento([15]))
print(maior_aumento([]))
