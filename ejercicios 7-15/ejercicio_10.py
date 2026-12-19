#Dado un número entero, imprimir la cantidad de ceros que hay al final del número. Hasta aquí para el sabado 20/12

numero = 12000000

texto = str(abs(numero))
ceros = len(texto) - len(texto.rstrip("0"))
print(ceros)


# Martu: Muy bien!! Como TODO, te invito a que pruebes resolver este mismo ejercicio usando un bucle for... :)


numero_for = 1204000
texto_for = str(abs(numero_for))

ceros_for = 0
for digito in reversed(texto_for):
    if digito == "0":
        ceros_for += 1
    else:
        break

print("Con for:", ceros_for)

# Martu: Excelente!! :)
