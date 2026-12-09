"""
Create the Employee class that can register a name, a department and a position. The class must have a method that allow the employee to introduce itself."""

class Funcionario:
    def __init__(self, nome, setor, cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentacao(self):
        print (f"Meu nome é {self.nome}, trabalho de {self.cargo} no setor {self.setor}.\n")

    def __str__(self):
        return f"Meu nome é {self.nome}, trabalho de {self.cargo} no setor {self.setor}.\n"


## Instanciando um objeto
funcionario01 = Funcionario("Heitor", "Chocolate", "Operador")
funcionario01.apresentacao()
print(funcionario01)