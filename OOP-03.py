"""
OOP-03 utiliza fundamentos de HERANÇA e ABSTRAÇÃO

Neste arquivo é utilizada a biblioteca ABS (Abstract Base Classes) para tornar classes e métodos abstratos.
An abstract class cannot be instantiated and the abstract method does not has an implementation inside the class, but it must be overwritten in the child classes.
"""

from abc import ABC, abstractmethod

## '(ABC)' declara como classe abstrata, a qual não pode ser instanciada
class Atleta(ABC): 

    def __init__(self, nome, idade, peso):

        self.nome = nome
        self.idade = idade
        self.peso = peso

## Declara um método da classe mãe, que pode ser chamado nas classes filhas.
    def aniversario(self):
        self.idade += 1

## Declara um método abstrado, este não possui nenhuma implementação, precisa ser completado na classe filha
    @abstractmethod   
    def treinar(self):
        pass


class Corredor(Atleta): ## classe mãe: Atleta | classe filha: Corredor

    def __init__(self, nome, idade, peso, pace, velocidade_maxima):
        super().__init__(nome, idade, peso)  ## Atributos da classe pai (herança)
        self.pace_atual = pace
        self.velocidade_maxima = velocidade_maxima

    def treinar(self):
        return f"{self.nome} está correndo a um pace de {self.pace_atual}Km/h!\n" ## Método abstrado para a classe Corredor
                                                                                  ## Caso não fazer a implementação, irá dar erro

corredor01 = Corredor('José', 43, 87, 20, 50)
print(corredor01.treinar())

class Bodybuilder(Atleta):

    def __init__(self, nome, idade, peso, pr_terra):
        super().__init__(nome, idade, peso)
        self.pr_terra = pr_terra

    def treinar(self):                                                             ## Método abstrato para a classe Bodybuilder
        return f"O novo PR no levantamento terra de {self.nome} é {self.pr_terra}Kg!" 

    def cutting(self, calorias):                                                   ## Método da classe filha, não é herança!
        return f"{self.nome} está em um cutting com {calorias} Kal a menos."

jorlan = Bodybuilder('jorlan', 54, 117, 250)
print(jorlan.treinar())
print(jorlan.cutting(1000))

class Boxeador(Atleta):

    def __init__(self, nome, idade, peso, cartel):
        super().__init__(nome, idade, peso)
        self.cartel = cartel

    def treinar(self, adversario):
        return f"{self.nome} está em um sparring contra {adversario}."

    def pular_corda(self):                ## Método da classe filha, não é herança!
        for i in range(1, 11):
            print(f"{i} >", end = " ")

print()
rocky = Boxeador('Rocky', 56, 78, '13-0-0')
print(rocky.treinar('Charles Oliveira'))
rocky.pular_corda()
print(f"\n{rocky.idade}")
rocky.aniversario()
print(rocky.idade)


        
