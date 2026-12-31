#Dada una cadena, devolverla con cada palabra dada vuelta (invirtiendo sus caracteres), manteniendo el orden de las palabras y los espacios.
#Ejemplo: "Esto es ejemplo" → "otsE se olpmeje"

cadena = "tengo un perro"

def invertir_palabras(cadena):
    palabras = cadena.split(" ")
    resultado = []

    for palabra in palabras:
        resultado.append(palabra[::-1])

    texto_final = " ".join(resultado)
    return texto_final

print(invertir_palabras(cadena))

# Martu: Rehacer. Recordá que tenés que resolver los ocho ejercicios usando funciones!

# Martu: Muy bien!