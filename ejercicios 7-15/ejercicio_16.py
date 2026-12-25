#dada una lista de palabras, generar un diccionario cuyas claves sean palabras y cuyos  valores sean la cantidad de letras

palabras = ["robot" , "sensor" , "pala" , "motor"]
conteo = {}

for palabra in palabras:
    conteo[palabra] = conteo.get(palabra, 0) + 1

print(conteo)

# Martu: Excelente! Lo que sí, te recomendaría que pongas el print del diccionario fuera del for, para que no se imprima en cada iteración.

# Martu: Genial!!