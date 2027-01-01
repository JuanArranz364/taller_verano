
class Perro:
    vacunasObligatorias = ["rabia", "moquillo", "parvovirus"]

    def __init__(self, color, nombre, raza):
        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = 0
        self.vacunasRecibidas = []
        self.hambre = 3
        self.energia = 5

    def etapa(self):
        if self.edad < 1:
            return "cachorro"
        elif self.edad <= 7:
            return "adulto"
        else:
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
        if vacuna not in self.vacunasRecibidas:
            self.vacunasRecibidas.append(vacuna)
            return True
        return False

    def vacunasFaltantes(self):
        faltan = []
        for v in Perro.vacunasObligatorias:
            if v not in self.vacunasRecibidas:
                faltan.append(v)
        return faltan

    def alimentar(self, cantidad):
        if cantidad <= self.hambre:
            self.hambre = self.hambre - cantidad
            sobro = 0
        else:
            sobro = cantidad - self.hambre
            self.hambre = 0

        if self.hambre == 0:
            print(self.nombre + " Estoy lleno!")
        return sobro

    def puedeJugar(self):
        return self.energia >= 2 and self.hambre < 5

    def jugar(self, otroPerro):
        if self is otroPerro:
            return False
        if not self.puedeJugar() or not otroPerro.puedeJugar():
            return False

        self.energia = self.energia - 2
        self.hambre = self.hambre + 1
        if self.hambre > 5:
            self.hambre = 5

        otroPerro.energia = otroPerro.energia - 2
        otroPerro.hambre = otroPerro.hambre + 1
        if otroPerro.hambre > 5:
            otroPerro.hambre = 5

        return True

    def dormir(self):
        self.energia = 5
        self.hambre = self.hambre + 1
        if self.hambre > 5:
            self.hambre = 5


def repartirComida(perros, porciones):
    while porciones > 0:
        mas_hambre = None
        for p in perros:
            if p.hambre > 0:
                if mas_hambre is None or p.hambre > mas_hambre.hambre:
                    mas_hambre = p
        if mas_hambre is None:
            break
        mas_hambre.alimentar(1)
        porciones = porciones - 1
    return porciones
