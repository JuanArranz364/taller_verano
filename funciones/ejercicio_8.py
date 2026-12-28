#Dadas una cadena C1, y una cadena C2, devolver la posición de la SEGUNDA vez que aparece C2 dentro de C1. Si no aparece o lo hace una sola vez, devolver None.
#Ejemplo: "Esto es una estatua", "st" -> 13 / "Esto es una estatua", "una" -> None

c1 = "esto es una estatua"
c2 = "est"
primera = c1.find(c2)

if primera == -1:
    resultado = None
else:
    segunda = c1.find(c2, primera + 1)
    if segunda == -1:
        resultado = None
    else:
        resultado = segunda

print(resultado)

# Martu: Rehacer usando funciones! :)