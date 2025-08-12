
class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario 

class Gerente(Funcionario):
    def __init__(self, nome, salario):
        super().__init__(nome, salario)

    def calcular_bonus(self):
        bonus = self.salario * 1.2 
        print(f"Bônus do gerente {self.nome}: {bonus}")

class Desenvolvedor(Funcionario):
    def __init__(self, nome, salario):
        super().__init__(nome, salario)

    def calcular_bonus(self):
        bonus = self.salario * 1.1
        print(f"Bônus do desenvolvedor {self.nome}: {bonus}")

# Teste
ger = Gerente("Kaio", 1000)
dev = Desenvolvedor("Nick", 5000)

ger.calcular_bonus()
dev.calcular_bonus()
