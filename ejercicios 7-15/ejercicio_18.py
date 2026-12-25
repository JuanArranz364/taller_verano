#El programa genera un número secreto entre 1 y 100.
import random # poner esta línea al principio para importar la librería de generación de números aleatorios.
nume=random.randint(1, 100) # Esta línea genera un número aleatorio entre 1 y 100, curiosamente, incluido el 100!
#El usuario debe intentar adivinarlo ingresando números. Después de cada intento, el programa debe indicar si el número secreto es mayor o menor que el 
# ingresado. Cuando el usuario acierta, debe felicitarlo e imprimir la cantidad de intentos realizados.

secreto = random.randint(1, 100)
intentos = 0

while True:
    numero = int(input("Ingresá un número del 1 al 100: "))
    intentos += 1

    if numero < secreto:
        print("El número secreto es mayor.")
    elif numero > secreto:
        print("El número secreto es menor.")
    else:
        print(f"¡felicidades! Adivinaste en {intentos} intentos.")
        break

# Martu: Excelente!!