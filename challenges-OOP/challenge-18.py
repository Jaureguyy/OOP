"""
Create the Churrasco class that can show how many people will be at the barbecue, how much meat must be bought, the barbecue's price and the cost per person.
"""

class Churrasco:
    # Atributos de classe:
    custo_carne:float = 80
    quantidade_individual:int = 0.400 # Já está em gramas para não converter depois

    def __init__(self, titulo, pessoas):
        self.nome = titulo
        self.quantidade_pessoas:int = pessoas

    def calcular_total_carne(self) -> float:  
        return self.quantidade_pessoas * Churrasco.quantidade_individual

    def calcular_custo_total(self) -> float:
        return self.calcular_total_carne() * Churrasco.custo_carne

    def calcular_custo_individual(self) -> float:
        return self.calcular_custo_total() / self.quantidade_pessoas

    def analisar(self):
        return f"""
Analisando {self.nome} para {self.quantidade_pessoas} convidados
Considerando que cada um consuma {Churrasco.quantidade_individual}Kg e o preço da carne é R${Churrasco.custo_carne:.2f}
É recomendado {self.calcular_total_carne()}Kg de carne, custando R${self.calcular_custo_total():.2f} no total
R${self.calcular_custo_individual():.2f} por pessoa
"""



## Instanciando objeto

churrasco = Churrasco("Festa na Chácara", 10)
print(churrasco.analisar())