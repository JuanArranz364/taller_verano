#Dado un número entero positivo, realizar repetidamente las siguientes operaciones:
#Si es par, dividirlo por 2.
#Si es impar, multiplicarlo por 3 y sumarle 1.
#Terminar cuando el número llegue a 1. Imprimir los valores obtenidos y la cantidad de operaciones realizadas.
#Ejemplo para el número 6: 6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1 Cantidad de operaciones: 8

n = 10
secuencia = [n]
operaciones = 0

while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    secuencia.append(n)
    operaciones += 1

print(" -> ".join(str(x) for x in secuencia))
print("Cantidad de operaciones:", operaciones)

# Martu: Bien!!!
