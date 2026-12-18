"""
Create the polygon mother class, it must have: qnt_lados (attribute), perimetro() and area() (both abstract methods)
"""

from abc import ABC, abstractmethod
from rich import print

class Polygon(ABC):  ## Mother class

    def __init__(self, qntd_lados):
        self.qntd_lados = qntd_lados

    ## Abstract methods
    @abstractmethod   
    def perimetro(self):
        pass

    @abstractmethod
    def area(self):
        pass


class Quadrado(Polygon):

    def __init__(self, lado):
        super().__init__(4)
        self.lado = lado  ## side's size

    def perimetro(self):
        perimetro = self.lado * self.qntd_lados
        return f"Perimetro do Quadrado é [red]{perimetro}[/]"

    def area(self):
        area = self.lado*self.lado
        return f"A área do Quadrado é [red]{area}[/]"


p1 = Quadrado(5)
print(p1.perimetro())
print(p1.area())

class Trapezio(Polygon):

    def __init__(self, B, b, h, l1, l2):
        super().__init__(4)
        self.base_maior = B
        self.base_menor = b
        self.altura = h
        self.lado1 = l1
        self.lado2 = l2

    def perimetro(self):
        perimetro = self.base_maior + self.base_menor + self.lado1 + self.lado2
        return f"O perímetro do Trapézio é: [green]{perimetro}"

    def area(self):
        area = ((self.base_maior + self.base_menor) * self.altura) / 2
        return f"A área do Trapézio é [green]{area}"

p2 = Trapezio(10, 4, 4, 5, 5)
print(p2.perimetro())
print(p2.area())