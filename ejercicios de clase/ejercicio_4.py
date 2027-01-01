#Crear la clase RobotLucha, con el atributo fuerza (valor entre 1 y 10), y vivo (valor True o False, arranca en True). 
# Crear el constructor que recibe la fuerza. Crear un método agregarFuerza(valor), que aumenta la fuerza en ese valor, no superando 10. 
# Crear el método de instancia luchar(otroRobot), que recibe otro robot y devuelve True o False si ganó el robot que recibió el método, 
# y disminuye su fuerza en el valor de fuerza que tenía el otro robot. El robot que pierde pasa su atributo vivo a False.

#r1 = RobotLucha(8)
#r2 = RobotLucha(6)
#print(r1.fuerza)  # 8
#print(r2.fuerza)  # 6
#print(r1.luchar(r2))  # True
#print(r1.fuerza)  # 2
#print(r2.vivo)  # False
class RobotLucha:
    def __init__(self, fuerza):
        self.fuerza = max(1, min(10, fuerza))
        self.vivo = True

    def agregarFuerza(self, valor):
        self.fuerza = min(10, self.fuerza + valor)

    def luchar(self, otroRobot):
        if self.fuerza > otroRobot.fuerza:
            self.fuerza = self.fuerza - otroRobot.fuerza
            otroRobot.vivo = False
            return True
        else:
            self.fuerza = self.fuerza - otroRobot.fuerza
            self.vivo = False
            return False


# prueba del enunciado
r1 = RobotLucha(8)
r2 = RobotLucha(6)
print(r1.fuerza)          # 8
print(r2.fuerza)          # 6
print(r1.luchar(r2))      # True
print(r1.fuerza)          # 2
print(r2.vivo)            # False
print(r1.vivo)            # True
print(r2.fuerza)          # 6


# Martu: Muy bien! Como TODO, disminuí la fuerza del robot que recibe el método luchar en caso de que pierda.
# ejercicio corregido, feliz año nuevo!!!
# Gonzalo: Perfecto! Habría un pequeño detallito: en el método luchar, cuando un robot pierde, su fuerza se reduce a 0, no a un valor negativo. Pero como está muerto, mucho no importa ya... :)