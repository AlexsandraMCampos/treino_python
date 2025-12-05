class Conta:
    # método construtor da classe
    def __init__(self, numero, saldo, cliente):
        self.numero = numero
        self. saldo = saldo
        self. cliente = cliente
       
    def exibirSaldo(self):
        print(f'Conta:{self.numero}||', end='')
        print(f'Cliente:{self.cliente.nome}')
        print(f'Saldo: R$ {self.saldo:.2f}\n.')
     # método sacar
    def sacar(self, valor):
        if self.saldo >= valor:
            self.saldo -= valor
    def depositar(self, valor):
        self.saldo += valor