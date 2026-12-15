"""
Crie a classe Controle_Remoto, o objeto deve ter como atributos: volume, canal (atual), tv_ligada (booleano). Seus métodos serão para aumentar/diminuir o volume, passar ou voltar de canal, ligar/desligar a TV.
"""
# ------------------------------------------------------------

"""
Lógica que desenvolvi para solucionar os problemas:

-Volume e Canal: os dois serão um valor já predefinido. Volume=2 e canal=1 (pensando que a TV é nova de fábrica)

-Os métodos relacionados ao canal e volume (sempre um para aumentar/avançar e um diminuir/voltar) vão manipular o valor, sempre de um em um. Então caso o volume seja aumentado, o valor passa de 2 > 3.

-Para os seguintes casos:

#volume == 1 | volume == 5:
    O volume terá um limite máximo e mínimo, caso um método ultrapasse um dos dois (chegando a zero ou 6), o volume permanece igual.

#canal == 1 | canal == 5:
    O canal terá os mesmos limites, porém o comportamento será diferente. Diminuindo o canal == 1, ele irá virar 5 ; Aumentando o canal == 5, vai se tornar 1 (tendo um efeito de bate e volta).

-O output do volume e canal irão funcionar de maneiras semelhantes:

#Volume: Sempre será mostrado os 5 níveis, da cor verde será o volume atual, em branco o que "falta". Para calcular o que deve estar em verde ou em branco, irei pegar o volume_total - self.volume. Desta forma terá dois loops, o primeiro controla os atuais níveis de volume, quando self.volume == valor_atual um return ; Para o segundo loop continua com o resultado da subtração.

#Canal: Sempre será mostrado os 5 níveis, o canal atual terá uma marcação em verde. Para distinguir qual é o correto, terá um for para o print, sempre antes de executar a saída ele irá verificar se o canal atual é igual ao número de saída, caso seja faz a marcação.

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
            tv = Panel(f"{'Canal:':<20}{self.montar_canal()}\n{'Volume:':<20}{self.montar_volume()}", width = 35, title = ":green_circle:")
        else:
            tv = Panel(f":heavy_large_circle: [red]TV desligada![/]", title = ":red_circle:", width = 35)
        print(f"{'\n'*25}")
        print(tv)

    def montar_volume(self):
        volume = ""
        restante = 5 - self.volume
        for v in range(self.volume):
            volume += "[on green]  "
        for v in range(restante):
            volume += "[on white]  "
        return volume

    def montar_canal(self):
        canais = ""
        for i in range(1, 6):
            if i == self.canal:
                canais += f"[on green]{i}[/] "
            else:
                canais += f"{i} "
        return canais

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

## Rodando

controle01 = Controle_Remoto()
controle01.print_tela()
while True:
    opcao = input(f"< CH >     - VOL +    ")

    match opcao:
        case '@':
            controle01.ligar_tv()
            controle01.print_tela()
        case 'X':
            controle01.tv_ligada = False
            controle01.print_tela()
        case '<':
            controle01.voltar_canal(opcao)
        case '>':
            controle01.passar_canal(opcao)
        case '-':
            controle01.diminuir_volume(opcao)
        case '+':
            controle01.aumentar_volume(opcao)
        case '0':
            break
    



