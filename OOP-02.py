"""
OOP-02 terá como base uma classe para instanciar CLASSES BANCÁRIAS
"""

class ContaBancaria:
    """
    A classe ContaBancaria contém
     #Atributos:
    - ID
    - Titular
    - Saldo
     #Métodos:
    - Sacar()
    - Depositar()
    """

    def __init__(self, id, nome, saldo=0):
        self.id = int(id)
        self.titular = nome            
        self.saldo = int(saldo)     # Único atributo não obrigatório
        # Print dentro do __init__ para dar um retorno sobre o instanciamento de um objeto
        print(f"Conta {self.id} criada com {self.saldo} de saldo.")

conta1 = ContaBancaria(10, "Marcos", 190)
