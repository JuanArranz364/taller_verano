#Agregar el atributo hambre, que va a tener un valor entre 0 y 5. 0 es no hambriento, 5 es muy hambriento. Cuando se crea, arranca en nivel 3. Crear un método de instancia alimentar, que reciba una cantidad de comida y disminuya el hambre en esa cantidad. Si el hambre llega a 0, imprimir "Estoy lleno!".

class Perro:
    def __init__(self, color, nombre, raza, edad=0):
        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = edad
        self.hambre = 3

    def mostrar_datos(self):
        print(self.color)
        print(self.nombre)
        print(self.edad)
        print(self.raza)
        print(self.hambre)

    def felizCumple(self):
        self.edad += 1

    def alimentar(self, cantidad_comida):
        self.hambre = self.hambre - cantidad_comida
        if self.hambre <= 0:
            self.hambre = 0
            print("Estoy lleno!")


perro1 = Perro("marron", "Toby", "mestizo")
perro1.alimentar(2)
print(perro1.hambre)
perro1.alimentar(31)
print(perro1.hambre)

# Martu: Muy bien!!
