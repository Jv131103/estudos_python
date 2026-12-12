def escolher_transportadora(transportadoras):
    melhor = None
    for nome, preco, prazo_em_minutos in transportadoras:
        if preco <= 20 and prazo_em_minutos <= 45:
            if melhor is None:
                melhor = nome, preco, prazo_em_minutos
            if preco < melhor[1] or (preco == melhor[1] and prazo_em_minutos < melhor[2]):
                melhor = nome, preco, prazo_em_minutos

    return melhor[0] if melhor else melhor


print(escolher_transportadora([
    ("Moto A", 15, 50),
    ("Moto B", 18, 30),
    ("Moto C", 18, 25),
    ("Moto D", 22, 20)
]))
print(escolher_transportadora([
    ("Moto A", 25, 30),
    ("Moto B", 15, 60)
]))
print(escolher_transportadora([
    ("Moto A", 20, 45)
]))
print(escolher_transportadora([
    ("Moto A", 15, 40),
    ("Moto B", 18, 20)
]))
print(escolher_transportadora([
    ("Moto A", 18, 30),
    ("Moto B", 18, 20)
]))
print(escolher_transportadora([]))
print(escolher_transportadora([
    ("Moto A", 18, 20),
    ("Moto B", 15, 40)
]))
