# Perro con ficha veterinaria
# Crear la clase Perro, con los atributos color, nombre, raza, edad y vacunasRecibidas.

class Perro:
    vacunasObligatorias = ["rabia", "moquillo", "parvovirus"]

    def __init__(self, color, nombre, raza):
        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = 0
        self.vacunasRecibidas = []

    def etapa(self):
        if self.edad < 1:
            return "cachorro"
        if self.edad <= 7:
            return "adulto"
        return "mayor"

    def edadHumana(self):
        total = 0
        for anio in range(1, self.edad + 1):
            if anio == 1:
                total = total + 15
            elif anio == 2:
                total = total + 9
            else:
                total = total + 5
        return total

    def felizCumple(self):
        antes = self.etapa()
        self.edad = self.edad + 1
        ahora = self.etapa()
        if antes != ahora:
            print("Aviso: " + self.nombre + " paso a " + ahora)

    def vacunar(self, vacuna):
        if vacuna in self.vacunasRecibidas:
            return False
        self.vacunasRecibidas.append(vacuna)
        return True

    def vacunasFaltantes(self):
        faltan = []
        for v in Perro.vacunasObligatorias:
            if not (v in self.vacunasRecibidas):
                faltan.append(v)
        return faltan

    def mostrar(self):
        faltan = self.vacunasFaltantes()
        print(self.nombre + " (" + self.raza + ", " + self.color + ") Edad: " + str(self.edad) + " (" + str(self.edadHumana()) + " en años humanos) Etapa: " + self.etapa() + " Le faltan " + str(len(faltan)) + " vacunas obligatorias")

# pruebas sueltas:

luna = Perro("negro", "Luna", "caniche")
luna.edad = 3
luna.vacunar("rabia")
luna.mostrar()
print(luna.vacunasFaltantes())
