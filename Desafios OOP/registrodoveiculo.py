class Veículo:
    def __init__(self, make, model):
        self.make = make
        self.model = model

class Carro(Veículo):
    def __init__(self, make, model, portas):
        super().__init__(make, model)
        self.portas = portas

    def exibir_detalhes(self):
        print(f"O carro: {self.make}, Modelo: {self.model}, portas: {self.portas}.")
    

class Motocicleta(Veículo):
    def __init__(self, make, model, deslocamento):
        super().__init__(make, model)
        self.deslocamento = deslocamento

    def exibir_detalhes(self):
        print(f"A motocicleta: {self.make}, Modelo: {self.model}, deslocou: {self.deslocamento}km.")


x1 = Motocicleta("Honda", "CB160", 15)

gol = Carro("Wolksvagen", "Gol", 4)

gol.exibir_detalhes()
x1.exibir_detalhes()