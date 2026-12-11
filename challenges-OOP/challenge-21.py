"""
Crie a classe Caneta. O objeto instanciado deve ter como atributo cor e com_tampa(), caso a caneta esta tampada não será possível escrever. A classe terá o método de escrever na cor que o objeto tiver.
"""

# import rich

class Caneta:

    def __init__(self, cor, tampa = True):
        self.cor = cor
        self.com_tampa = tampa

    def escrever(self, texto):
        if not self.com_tampa:
            print(f"\nCor: {self.cor}")
            print(f"{texto}\n")
        else:
            print(f"Retire a tampa da caneta!\n\n")

    def retirar_tampa(self):
        self.com_tampa = False
        return self.com_tampa

texto = input(f"Escreva no caderno:\n")
caneta01 = Caneta("azul", False)
caneta01.escrever(texto)

caneta02 = Caneta("azul tubarão")
caneta02.escrever(texto)
caneta02.retirar_tampa()
caneta02.escrever(texto)