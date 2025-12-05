# 2. Criação dos objetos do banco
# sintaxe para criar um objeto
# objeto = Classe(atributos)

from clientes import Cliente
cliente1 = Cliente('João Gomes', '(11)3891-2353','001.564.741-78')
cliente2 = Cliente('Joana Carvalho', '(11)3981-3254','001.645.147-87')

from contas import Conta
conta1 = Conta(1,100.0,cliente1)
conta1.exibirSaldo()
conta1.depositar(200)
conta1.exibirSaldo()
conta2 = Conta(2, 1500.50, cliente2)
conta2.exibirSaldo()
conta2.sacar(500)
conta2.exibirSaldo()