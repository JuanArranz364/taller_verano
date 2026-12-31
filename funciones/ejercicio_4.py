#Dada una cadena, devolverla en formato "correcto": comenzando con mayúsculas y finalizando con un ..
#Ejemplo: "esto es ejemplo" → "Esto es ejemplo."

cadena = "me gusta la robotica......."

def formatear_oracion(cadena):
    texto = cadena.strip()
    if len(texto) == 0:
        return ""

    while texto.endswith("."):
        texto = texto[:-1]

    texto = texto.strip()
    if len(texto) == 0:
        return ""

    texto = texto[0].upper() + texto[1:]
    return texto + "."


print(formatear_oracion(cadena))

# Martu: Rehacer. Además de resolver el ejercicio usando funciones, tenés que manejar también casos en los que 
# la cadena tenga varios puntos o espacios al final/comienzo.

# Martu: Bien!