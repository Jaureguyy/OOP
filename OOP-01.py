# Start a new class
class Sobrevivente:
    # Class documentation
    """
    This class models a survivor, who has 'nome', 'idade', 'cidade', 'vida' and 'insanidade'.

    The attribute 'insanidade' is the survivor's insanity and if it is too high the person will get
    angry and can attack his friends or say strange things.
    """
    # Método Construtor
    def __init__(self, nome, idade, cidade, vida, insanidade):
        # Initialize instance attributes
        self.nome = nome
        self.idade = int(idade)
        self.cidade = cidade
        self.vida = int(vida)
        self.insanidade = int(insanidade)

    # Initilize instance methods
    def aniversario(self):
        self.idade += 1

    def estresse(self):
        self.insanidade += 14

    def curar(self):
        self.vida += 20

    def status(self):    # Este método status é apenas um demonstrativo, pois o __str__ já pode fazer a mesma coisa 
        print(f"""
Sobrevivente: {self.nome}
Vida: {self.vida}
Idade: {self.idade}
Insaniddade: {self.insanidade}
Cidade: {self.cidade}
""")

    def __str__(self):
        return (f"""
{self.nome} está com HP:{self.vida} e {self.insanidade} de insanidade""")

    def __getstate__(self):
        return (f"""A insanidade de {self.nome} é {self.insanidade}""")

# -------------------------------------------------------------------

# Initialize an object
s1 = Sobrevivente("Henry", 18, "Áurea", 43, 14)
# s1.status() 
print(s1)  ## Normalmente este print mostra a classe e endereço de mermória do objeto, porém o método .__str__() responsável pode ser alterado

# Print the attribute __doc__ (it is the docstring at the start of the class)
print(s1.__doc__)

# Call the .__getstate__() method and  read the.__dict__ attribute
print(s1.__dict__)   ## Show the object's attributes as a dictionary
print(s1.__getstate__()) ## The .__getstate__() method shows the object's state which can be overrided like it has been done. By default the output will be as .__dict__