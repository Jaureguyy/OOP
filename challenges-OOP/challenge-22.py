"""
Crie a classe Controle_Remoto, o objeto deve ter como atributos: volume, canal (atual), tv_ligada (booleano). Seus métodos serão para aumentar/diminuir o volume, passar ou voltar de canal, ligar/desligar a TV.
"""
# ------------------------------------------------------------

"""
Lógica que desenvolvi para solucionar os problemas:

-Volume e Canal: os dois serão um valor já predefinido. Volume=2 e canal=1 (pensando que a TV é nova de fábrica)

-Os métodos relacionados ao canal e volume (sempre um para aumentar/avançar e um diminuir/voltar) vão manipular o valor, sempre de um em um. Então caso o volume seja aumentado, o valor passa de 2 > 3. O output será um print que terá end='' dentro de um loop que percorre o valor de estado atual.

-Para os seguintes casos:

#volume == 1 | volume == 5:
    O volume terá um limite máximo e mínimo, caso um método ultrapasse um dos dois (chegando a zero ou 6), o volume permanece igual.

#canal == 1 | canal == 5:
    O canal terá os mesmos limites, porém o comportamento será diferente. Diminuindo o canal == 1, ele irá virar 5 ; Aumentando o canal == 5, vai se tornar 1 (tendo um efeito de bate e volta).

-Sempre no início de qualquer método o status da tv_ligada será verificado. A Tv por padrão sempre vem desligada 'False'
"""

from rich import print
from rich.panel import Panel

class Controle_Remoto:

    def __init__(self):
        self.tv_ligada = False
        self.volume = 2
        self.canal = 1

    def print_tela(self):
        if self.tv_ligada:
            tv = Panel(f"{'Canal:':<20}{self.canal}\n{self.montar_volume()}", width = 35, title = ":green_circle:")
        else:
            tv = Panel(f":heavy_large_circle: [red]TV desligada![/]", title = ":red_circle:", width = 35)
        print(tv)

    def montar_volume(self):
        barra = "[on white]  [/]" * self.volume
        return f"{'volume:':<20}{barra}"

    def ligar_tv(self):
        self.tv_ligada = True
        return self.tv_ligada

    def aumentar_volume(self, opcao):
        if not self.tv_ligada:
            return
        if opcao == '+':
            if self.volume == 5:
                self.volume = 5
            else:
                self.volume += 1
        else:
            return
        self.print_tela()

    def diminuir_volume(self, opcao):
        if not self.tv_ligada:
            return
        if opcao == '-':
            if self.volume == 1:
                self.volume = 1
            else: 
                self.volume -= 1
        else:
            return
        self.print_tela()

    def passar_canal(self, opcao):
        if not self.tv_ligada:
            return
        if opcao == '>':
            if self.canal == 5:
                self.canal = 1
            else:
                self.canal += 1
        else:
            return
        self.print_tela()

    def voltar_canal(self, opcao):
        if not self.tv_ligada:
            return
        if opcao == '<':
            if self.canal == 1:
                self.canal = 5
            else:
                self.canal -= 1
        else:
            return
        self.print_tela()

    
teste = Controle_Remoto()
teste.print_tela()

teste.ligar_tv()
teste.print_tela()

