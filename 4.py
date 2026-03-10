class Animal:
    def mover(self):
        print("El animal se mueve")

class Perro(Animal):
    def mover(self):
        print("El perro corre")

p = Perro()
p.mover()