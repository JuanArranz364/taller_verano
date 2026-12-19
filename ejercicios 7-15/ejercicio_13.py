#Dada una cadena, imprimir True si cumple simultáneamente las siguientes condiciones, o False en caso contrario:

cadena = "ABC123CBA"

largo_ok = len(cadena) == 9
extremos_ok = cadena[:3] == cadena[-3:][::-1]
centro = cadena[3:6]
centro_ok = len(set(centro)) == 3

resultado = largo_ok and extremos_ok and centro_ok
print(resultado)

# Martu: Excelente!! Te falta parte del enunciado...
