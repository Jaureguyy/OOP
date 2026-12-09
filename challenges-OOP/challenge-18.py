"""
Create the Churrasco class that can show how many people will be at the barbecue, how much meat must be bought, the barbecue's price and the cost per person.
"""

class Churrasco:
    """
    Considere 400g de carne por pessoa e o preço 75,00/kg
    """
    def __init__(self, titulo, pessoas):
        self.nome = titulo
        self.pessoas = float(pessoas)
        self. quantidade_carne = (self.pessoas * 400)/1000
        self.valor_total = (self.quantidade_carne * 75)
        self.valor_pessoa = self.valor_total / self.pessoas

    def analise(self):
        print(f"""
Analisando {self.nome} com {int(self.pessoas)} convidados:
Para {int(self.pessoas)} pessoas é necessário {self.quantidade_carne:.2f}Kg de carne
O valor total será de R${self.valor_total:.2f} e por pessoa R${self.valor_pessoa:.2f}
""")


## Instanciando objeto

churrasco = Churrasco("Festa na Chácara", 10)
churrasco.analise()