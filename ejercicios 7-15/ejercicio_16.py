#dada una lista de palabras, generar un diccionario cuyas claves sean palabras y cuyos  valores sean la cantidad de letras

palabras = ["robot" , "sensor" , "pala" , "motor"]
longitudes = {}

for palabra in palabras:
    longitudes[palabra] = len(palabra)

    print(longitudes)

# Martu: Excelente! Lo que sí, te recomendaría que pongas el print del diccionario fuera del for, para que no se imprima en cada iteración.