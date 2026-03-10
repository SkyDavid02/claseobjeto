class Perro:
    def sonido(self):
        return "Guau"

class Gato:
    def sonido(self):
        return "Miau"

def hacer_sonido(animal):
    print(animal.sonido())

hacer_sonido(Perro())
hacer_sonido(Gato())