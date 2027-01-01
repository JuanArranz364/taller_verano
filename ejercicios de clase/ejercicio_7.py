# 7. Círculos en el mapa
# En el mapa de un robot de rescate, cada zona peligrosa se representa con un círculo. Crear la clase Circulo, con los atributos x, y (la posición del centro) y radio.

import math


class Circulo:
    def __init__(self, x, y, radio):
        self.x = x
        self.y = y
        self.radio = radio

    def area(self):
        return math.pi * self.radio * self.radio

    def perimetro(self):
        return 2 * math.pi * self.radio

    def escalar(self, factor):
        self.radio = self.radio * factor

    def distancia(self, x, y):
        dx = self.x - x
        dy = self.y - y
        return math.sqrt(dx * dx + dy * dy)

    def contienePunto(self, x, y):
        if self.distancia(x, y) <= self.radio:
            return True
        return False

    def relacion(self, otroCirculo):
        d = self.distancia(otroCirculo.x, otroCirculo.y)
        suma = self.radio + otroCirculo.radio
        if self.radio > otroCirculo.radio:
            dif = self.radio - otroCirculo.radio
        else:
            dif = otroCirculo.radio - self.radio

        if d > suma:
            return "separados"
        elif d <= dif:
            return "uno dentro del otro"
        else:
            return "se tocan"


def esSeguro(x, y, zonas):
    for zona in zonas:
        if zona.contienePunto(x, y):
            return False
    return True


def caminoSeguro(puntos, zonas):
    for punto in puntos:
        x = punto[0]
        y = punto[1]
        if not esSeguro(x, y, zonas):
            return punto
    return None
