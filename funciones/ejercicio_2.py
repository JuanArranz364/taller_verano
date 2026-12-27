#Dada una cadena, devolver la cantidad de . que tiene al comienzo la cadena.
#Ejemplo: ".....casa" -> 5

cadena = ".....casa"
cantidad = 0

for caracter in cadena:
    if caracter == ".":
        cantidad += 1
    else:
        break

print(cantidad)