"""
Create the 'Livro' class that receives the total number of a book's pages as an instance attribute and has a method which skips X pages.
It must validate if the book ends to not allow pass the limit.
"""
import time

class Livro:

    def __init__(self, nome, paginas):
        self.titulo = nome
        self.total_paginas:int = paginas
        self.pagina_atual = 1

        print(f"Você abriu o livro '{self.titulo}'.\nPágina atual: {self.pagina_atual} | Total de páginas: {self.total_paginas}\n")

    def __str__(self):
        return f"Página atual: {self.pagina_atual}"

    def limite_paginas(self):
        if self.pagina_atual == self.total_paginas:
            print(f"\nVocê chegou ao final do livro!!!")                     # Para registrar, a def ler_paginas é um loop que para
            return True                                                      # através do return feito na verificação da def
        else:                                                                # limite_paginas(). Outros pontos importantes e 
            return False                                                     # 'fundamentais' é somar 1 página antes de qualquer 
                                                                             
    def ler_paginas(self,quantidade):                                        # print, caso ao contrário ele irá chegar na última 
        for pagina in range(quantidade):                                     # página, porém sempre mostrará a página anterior
            if not self.limite_paginas():                                    
                self.pagina_atual += 1                                       
                print(f"Pag {self.pagina_atual} >", end = " ", flush = True) # Adiciona flush = True -> Assim ele da print na hora
                time.sleep(0.3)                                              # e os prints não são descarregados de uma vez pelo 
        print(f"Você está na página {self.pagina_atual}\n")                  # buffer 

livro01 = Livro("Entendendo Algorítmos", 50)
livro01.ler_paginas(10)
# print(livro01)
livro01.ler_paginas(10)
# print(livro01)
livro01.ler_paginas(15)
# print(livro01)
livro01.ler_paginas(15)
# print(livro01)
