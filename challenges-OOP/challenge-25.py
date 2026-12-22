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
    def validar_distancia(self, distancia):
        pass

    def calc_frete(self, distancia):
        if self.validar_distancia(distancia):
            frete = self.taxa * distancia
            return frete
        else:
            return None

# ---------CHILD CLASSES---------------------

class Moto(Transporte):

    def validar_distancia(self, distancia):    # Como a moto não possui limite mínimo nem máximo, ela apenas retorna True
        return True                            # É importante que receba a distancia como parâmetro para não gerar erro

class Caminhao(Transporte):

    limite_distancia = 50

    def validar_distancia(self, distancia):
        if distancia >= Caminhao.limite_distancia:
            return True
        else:
            raise ValueError(f"A distância mínima é {Caminhao.limite_distancia} km\n")

class Drone(Transporte):

    limite_distancia = 10

    def validar_distancia(self, distancia):
        if distancia <= Drone.limite_distancia:
            return True
        else:
            raise ValueError(f"A distância máxima é [red]{Drone.limite_distancia} km[/]\n")

#---------------INSTANCES------------------------------

distancia = 10
moto01 = Moto(1.5)
print(f"O frete da moto01 é: [green]R${moto01.calc_frete(distancia)}[/]\n")


distancia = 50
caminhao01 = Caminhao(10)
try:
    print(f"Frete do caminhao01 ficou [green]R${caminhao01.calc_frete(distancia)}[/]\n")
except ValueError as erro:
    print(f"[red]{erro}[/]")



distancia = 10
drone01 = Drone(5)
try:
    print(f"Frete do drone01 ficou [green]R${drone01.calc_frete(distancia)}[/]")
except ValueError as erro:
    print(f"[red]{erro}[/]")







    
