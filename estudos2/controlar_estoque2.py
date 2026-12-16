def controlar_estoque(estoque_inicial, movimentos):
    estoque = estoque_inicial
    menor_estoque = estoque

    recusas = 0

    for movimento in movimentos:
        soma = estoque + movimento
        if soma >= 0:
            estoque += movimento
            if estoque < menor_estoque:
                menor_estoque = estoque
        else:
            recusas += 1

    return estoque, menor_estoque, recusas


print(controlar_estoque(6, [-4, -5, 3, -2]))
print(controlar_estoque(3, [-3, 4, -2]))
print(controlar_estoque(7, []))
print(controlar_estoque(0, [4, -9, 2]))
print(controlar_estoque(5, [-6, -4, -1, 0]))
