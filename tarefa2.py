#Exercicio de POO com Python

class Conta:
    def __init__(self, numero, titular, saldo=0.0):
        self.numero = numero
        self.titular = titular
        self.saldo = saldo
    
    def sacar(self, valor):
        if 0 < valor <= self.saldo:
            self.saldo -= valor
            return True
        else:
            return False
    
    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            return True
        else:
            return False
    
    def transferir(self, destino, valor):
        if self.sacar(valor):
            destino.depositar(valor)
            return True
        else:
            return False
    
    def __str__(self):
        return f"Conta {self.numero} - Titular: {self.titular} - Saldo: R$ {self.saldo:.2f}"


class Banco:
    def __init__(self):
        self.contas = []
    
    def criar_conta(self, numero, titular, saldo=0.0):
        if self.buscar_conta(numero):
            print("Já existe uma conta com esse número!")
            return None
        conta = Conta(numero, titular, saldo)
        self.contas.append(conta)
        print("Conta criada com sucesso!")
        return conta
    
    def listar_contas(self):
        if not self.contas:
            print("Nenhuma conta cadastrada.")
        else:
            for conta in self.contas:
                print(conta)
    
    def buscar_conta(self, numero):
        for conta in self.contas:
            if conta.numero == numero:
                return conta
        return None
    
    def deletar_conta(self, numero):
        conta = self.buscar_conta(numero)
        if conta:
            self.contas.remove(conta)
            print("Conta removida com sucesso!")
        else:
            print("Conta não encontrada.")


class Menu:
    def __init__(self):
        self.banco = Banco()
    
    def exibir(self):
        while True:
            print("\n=== Banco ===")
            print("1 - Criar Conta")
            print("2 - Listar Contas")
            print("3 - Buscar Conta")
            print("4 - Apagar Conta")
            print("5 - Sacar")
            print("6 - Depositar")
            print("7 - Transferir")
            print("0 - Sair")
            
            try:
                opcao = int(input("Escolha uma opção: "))
            except ValueError:
                print("Digite um número válido!")
                continue
            
            if opcao == 0:
                print("Saindo...")
                break
            
            elif opcao == 1:
                numero = int(input("Número da conta: "))
                titular = input("Titular: ")
                saldo = float(input("Saldo inicial: R$ "))
                self.banco.criar_conta(numero, titular, saldo)
            
            elif opcao == 2:
                self.banco.listar_contas()
            
            elif opcao == 3:
                numero = int(input("Número da conta: "))
                conta = self.banco.buscar_conta(numero)
                if conta:
                    print(conta)
                else:
                    print("Conta não encontrada.")
            
            elif opcao == 4:
                numero = int(input("Número da conta: "))
                self.banco.deletar_conta(numero)
            
            elif opcao == 5:
                numero = int(input("Número da conta: "))
                valor = float(input("Valor do saque: R$ "))
                conta = self.banco.buscar_conta(numero)
                if conta and conta.sacar(valor):
                    print("Saque realizado!")
                else:
                    print("Erro no saque.")
            
            elif opcao == 6:
                numero = int(input("Número da conta: "))
                valor = float(input("Valor do depósito: R$ "))
                conta = self.banco.buscar_conta(numero)
                if conta and conta.depositar(valor):
                    print("Depósito realizado!")
                else:
                    print("Erro no depósito.")
            
            elif opcao == 7:
                origem = int(input("Conta de origem: "))
                destino = int(input("Conta de destino: "))
                valor = float(input("Valor da transferência: R$ "))
                conta_origem = self.banco.buscar_conta(origem)
                conta_destino = self.banco.buscar_conta(destino)
                if conta_origem and conta_destino and conta_origem.transferir(conta_destino, valor):
                    print("Transferência realizada!")
                else:
                    print("Erro na transferência.")
            
            else:
                print("Opção inválida!")


if __name__ == "__main__":
    Menu().exibir()
