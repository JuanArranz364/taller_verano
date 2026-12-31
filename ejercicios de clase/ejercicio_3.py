#Crear la clase Circulo, con el atributo radio. Crear el constructor que recibe el radio. Crear un método que calcule el área. Crear un método que calcule el perímetro.

import math


class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2

    def perimetro(self):
        return 2 * math.pi * self.radio


c1 = Circulo(5)
print(c1.area())
print(c1.perimetro())

# Martu: Genial!