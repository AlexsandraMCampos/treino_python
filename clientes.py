#1. Criamos a classe Cliente 
# Uma função dentro de uma classe é chamada de método 
# e este está atrelado a um objeto.
# O primeiro parâmetro do método é chamado de self
# e os demais parâmetros do método são 
# os valores para instanciar o objeto criado
# Os argumentos enviados para ele configuram os 
# atributos do objeto que será criado


class Cliente:
    def __init__(self, nome, telefone, cpf):
        self.nome = nome
        self.telefone = telefone
        self.cpf = cpf