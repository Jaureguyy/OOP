"""
OOP-02 terá como base uma classe para instanciar CLASSES BANCÁRIAS
"""

class ContaBancaria:
    """
    A classe ContaBancaria contém
     #Atributos:         #Métodos:
    - iD              |  - .depositar()
    - titular         |  - .sacar()
    - saldo           |  - .
    """

    def __init__(self, id, nome, saldo=0):
        self.id = int(id)
        self.titular = nome            
        self.saldo = float(saldo)     # Único atributo não obrigatório
        # Print dentro do __init__ para dar um retorno sobre o instanciamento de um objeto
        print(f"Conta {self.id} criada com R${self.saldo:.2f} de saldo.\n")

    def __str__(self):
        return (f"""
TITULAR: {self.titular}
ID: {self.id}
SALDO: R${self.saldo}
""")

    def depositar(self, valor):
        self.saldo += valor
        print (f"R${valor:.2f} depositdado(s) na conta ID: {self.id}\n")

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
            print (f"SAQUE REALIZADO | Novo saldo: {self.saldo:.2f}")
        else:
            print (f"SAQUE NEGADO | Saldo insuficiente!!!")


# ----------- OBJETOS ------------------

# print(ContaBancaria.__doc__)     # Mostra a documentação
conta1 = ContaBancaria(15, "Marcos", 190.05)    # Insatancia um novo objeto
conta2 = ContaBancaria(1, "Jhonny Sneaky", 5_000.50) # Instancia um segundo objeto
print(conta2)    # __self__ do objeto conta2

conta1.depositar(15)
conta2.sacar(10_000)
conta2.sacar(2_000.50)


