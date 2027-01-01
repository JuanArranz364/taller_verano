# 8. Torneo de robots
# Crear la clase RobotLucha, con los atributos nombre, tipo ("fuego", "agua" o "planta"), fuerza (valor entre 1 y 10), vivo (arranca en True) y victorias (arranca en 0).


class RobotLucha:
    fuerzaMaxima = 10
    bonus = 3
    ventajas = {
        "fuego": "planta",
        "planta": "agua",
        "agua": "fuego"
    }

    def __init__(self, nombre, tipo, fuerza):
        self.nombre = nombre
        self.tipo = tipo
        if fuerza < 1:
            fuerza = 1
        if fuerza > RobotLucha.fuerzaMaxima:
            fuerza = RobotLucha.fuerzaMaxima
        self.fuerza = fuerza
        self.vivo = True
        self.victorias = 0

    def agregarFuerza(self, valor):
        self.fuerza = self.fuerza + valor
        if self.fuerza > RobotLucha.fuerzaMaxima:
            self.fuerza = RobotLucha.fuerzaMaxima

    def poder(self, otroRobot):
        total = self.fuerza
        if RobotLucha.ventajas[self.tipo] == otroRobot.tipo:
            total = total + RobotLucha.bonus
        return total

    def luchar(self, otroRobot):
        if not self.vivo or not otroRobot.vivo or self is otroRobot:
            return None

        p1 = self.poder(otroRobot)
        p2 = otroRobot.poder(self)

        if p1 > p2:
            self.fuerza = self.fuerza - p2
            if self.fuerza < 1:
                self.fuerza = 1
            self.victorias = self.victorias + 1
            otroRobot.vivo = False
            return self
        elif p2 > p1:
            otroRobot.fuerza = otroRobot.fuerza - p1
            if otroRobot.fuerza < 1:
                otroRobot.fuerza = 1
            otroRobot.victorias = otroRobot.victorias + 1
            self.vivo = False
            return otroRobot
        else:
            self.vivo = False
            otroRobot.vivo = False
            return None


def torneo(robots):
    if len(robots) == 0:
        return None

    actual = robots[0]
    i = 1
    while i < len(robots):
        rival = robots[i]
        ganador = actual.luchar(rival)
        if ganador is not None:
            ganador.agregarFuerza(4)
            actual = ganador
        else:
            if i + 1 < len(robots):
                actual = robots[i + 1]
                i = i + 1
            else:
                actual = None
                break
        i = i + 1

    return actual
