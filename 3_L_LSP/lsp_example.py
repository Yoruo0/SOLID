class Animal:
    def comer(self):
        print("O animal esta comendo.")

    def Andar(self):
        print("O animal esta andando na jaula.")

class Felino(Animal):
    def lamber(self):
        print("O felino esta lembendo o proprio pelo.")

class Leao(Felino):
    def rugir(self):
        print("O leao esta rugindo")

class Pessoa:
    def observa(self, animal: Animal):
        animal.comer()

renatinho = Pessoa()
animal = Animal()
felino = Felino()
leao = Leao()

renatinho.observa(leao)