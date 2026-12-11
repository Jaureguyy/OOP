"""
Crie a classe Gamer, o objeto instanciado irá receber o nome da pessoa e seu nickname. A classe precisa ter o método .adicionar_jogo_favorito() realiza bem o que o nome diz, e também .ficha() o qual mostra as informações do jogador e os jogos preferidos em ordem alfabética
"""

class Gamer:
    def __init__(self, nome, nickname):
        self.nome = nome
        self.nickname = nickname
        self.jogos_favoritos = []

    def adicionar_jogo_favorito(self, jogo):
        self.jogos_favoritos.append(jogo)

    def ficha(self):
        print (f"""
Nome: {self.nome} | Nickname: {self.nickname}
\nJogos favoritos:
""")
        for jogo in self.jogos_favoritos:
            print(f"- {jogo}")

jogador01 = Gamer("Yuri", "SuaMaeAquelaUrsa")
jogador01.adicionar_jogo_favorito("Project Zomboid")
jogador01.adicionar_jogo_favorito("Warzone")
jogador01.ficha()