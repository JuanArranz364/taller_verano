#Dada una cadena, devolverla en formato "correcto": comenzando con mayúsculas y finalizando con un ..
#Ejemplo: "esto es ejemplo" → "Esto es ejemplo."

cadena = "me gusta la robotica"

if len(cadena) > 0:
    cadena = cadena[0].upper() + cadena[1:]
    if not cadena.endswith("."):
        cadena = cadena + "."

print(cadena)

# Martu: Rehacer. Además de resolver el ejercicio usando funciones, tenés que manejar también casos en los que 
# la cadena tenga varios puntos o espacios al final/comienzo.