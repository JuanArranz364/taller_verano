#¿Existe un método "opuesto" a join? Buscarlo y dar un ejemplo de uso. "1,2,3,4,5" -> [1, 2, 3, 4, 5]
texto = "1,2,3,4,5"

partes = texto.split(",")
numeros = [int(x) for x in partes]

print("Lista resultante:", numeros)
