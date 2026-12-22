"""
Create a Transporte class with 'taxa' attribute and calc_frete() method. The 'taxa' is used to calculate 'frete': calc_frete() = taxa * distancia = frete.
The child classes limits:
 - Drone: max distance = 10 km
 - Moto: no limit
 - Caminhao: min distance = 50 km
"""

from abc import ABC, abstractmethod
from rich import print

class Transporte(ABC): 

    def __init__(self, taxa):
        self.taxa = taxa

    @abstractmethod
    def calc_frete(self, distancia):   # Optei por não colocar a distancia como atributo de instância por conta que o mesmo transporte
        pass                           # pode fazer diferentes viagens com diferentes distâncias. Desta maneira só recebe 'taxa' como 
                                       # atributo, utilizado para calcular o frete.


# ---------CHILD CLASSES---------------------

class Moto(Transporte):

    def __init__(self,taxa):
        super().__init__(taxa)

    def calc_frete(self, distancia):     # A moto não possui limite mínimo nem máximo, pode fazer a viagem que for
        frete = self.taxa * distancia
        return f"O frete da moto ficou: [green]R${frete:.2f}[/]"

class Caminhao(Transporte):

    def __init__(self, taxa):
        super().__init__(taxa)

    def calc_frete(self, distancia):
        if distancia > 50:
            frete = self.taxa * distancia
            return f"O frete do caminhão ficou: [green]R${frete:.2f}[/]"
        else:
            return f"A distância mínima para transportar é de [red]50 km[/]"

class Drone(Transporte):

    def __init__(self, taxa):
        super().__init__(taxa)

    def calc_frete(self, distancia):
        if distancia < 10:
            frete = self.taxa * distancia
            return f"O frete do drone ficou: [green]R${frete:.2f}[/]"
        else:
            return f"A distância máxima de transporte é [red]10 km[/]"

#---------------INSTANCES------------------------------

distancia = 10
moto01 = Moto(1.5)
print(f"{moto01.calc_frete(distancia)}\n")

distancia = 100
caminhao01 = Caminhao(10)
print(f"{caminhao01.calc_frete(distancia)}\n")

distancia = 5
drone01 = Drone(5)
print(f"{drone01.calc_frete(distancia)}\n")








    
