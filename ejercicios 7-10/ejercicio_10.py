#Dado un número entero, imprimir la cantidad de ceros que hay al final del número. Hasta aquí para el sabado 20/12

numero = 12000

texto = str(abs(numero))
ceros = len(texto) - len(texto.rstrip("0"))
print(ceros)