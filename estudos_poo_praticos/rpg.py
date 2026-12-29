
class Personagem:
    DIFICULDADE = {
        "facil": 10,
        "medio": 20,
        "media": 20,
        "dificil": 40
    }

    def __init__(self, nome):
        self.nome = nome
        self._experiencia = 0

    @property
    def experiencia(self):
        return self._experiencia

    def concluir_missao(self, dificuldade="facil"):
        if dificuldade not in self.DIFICULDADE:
            raise ValueError("Dificuldade inexistente:\nDigite apenas: ['facil', 'medio', 'dificil']")

        self._experiencia += self.DIFICULDADE[dificuldade]


class Mago(Personagem):
    DIFICULDADE_M = {
        "facil": 0,
        "medio": 5,
        "media": 5,
        "dificil": 0
    }

    def concluir_missao(self, dificuldade):
        super().concluir_missao(dificuldade)
        self._experiencia += self.DIFICULDADE_M[dificuldade]


class Guerreiro(Personagem):
    DIFICULDADE_G = {
        "facil": 0,
        "medio": 0,
        "media": 0,
        "dificil": 5
    }

    def concluir_missao(self, dificuldade):
        super().concluir_missao(dificuldade)
        self._experiencia += self.DIFICULDADE_G[dificuldade]


guerreiro = Guerreiro("Arthur")
mago = Mago("Merlin")

guerreiro.concluir_missao("dificil")
mago.concluir_missao("media")

assert guerreiro.experiencia == 45
assert mago.experiencia == 25

guerreiro2 = Guerreiro("Ragnar")
mago2 = Mago("Gandalf")

guerreiro2.concluir_missao("facil")
mago2.concluir_missao("dificil")

assert guerreiro2.experiencia == 10
assert mago2.experiencia == 40
