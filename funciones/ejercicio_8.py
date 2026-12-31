#Dadas una cadena C1, y una cadena C2, devolver la posición de la SEGUNDA vez que aparece C2 dentro de C1. Si no aparece o lo hace una sola vez, devolver None.
#Ejemplo: "Esto es una estatua", "st" -> 13 / "Esto es una estatua", "una" -> None

def buscar_segunda_aparicion(texto, subcadena):
    primera = texto.find(subcadena)
    if primera == -1:
        return None

    segunda = texto.find(subcadena, primera + 1)
    if segunda == -1:
        return None

    return segunda

c1 = "esto es una estatua"
c2 = "est"
print(buscar_segunda_aparicion(c1, c2))


# Martu: Rehacer usando funciones! :)
#otra vez pido disculpas por mi tardanza :)

# Martu: Perfecto! No te preocupes :)