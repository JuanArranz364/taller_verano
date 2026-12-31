#Crear la clase Perro, con los atributos color, nombre, edad, raza. Crear el constructor que recibe color, nombre y raza. La edad por defecto es 0. Crear un método que imprima todos los atributos. Crear un método de instancia felizCumple, que aumenta la edad en 1.

class Perro:
    def __init__(self, color, nombre, raza, edad=0):
        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = edad

    def mostrar_datos(self):
        print(self.color)
        print(self.nombre)
        print(self.edad)
        print(self.raza)

    def felizCumple(self):
        self.edad += 1


perro1 = Perro("marron", "Toby", "mestizo")
perro1.mostrar_datos()
perro1.felizCumple()
print(perro1.edad)

# Martu: Perfecto!
