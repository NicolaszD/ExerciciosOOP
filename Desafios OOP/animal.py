class Animal:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound


class Cachorro(Animal):
    def __init__(self, name):
        super().__init__(name, "Au Au")

    def fazer_som(self):
        print(f"{self.name} faz: Au Au")


class Gato(Animal):
    def __init__(self, name):
        super().__init__(name, "Miau")

    def fazer_som(self):
        print(f"{self.name} faz: Miau")



cachorro = Cachorro("Kaio")
gato = Gato("Caylon")

cachorro.fazer_som()
gato.fazer_som()
