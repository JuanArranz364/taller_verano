#Dada una cadena, devolver una lista dividiendo la cadena en subcadenas de dos caracteres. Si tiene un nro impar de caracteres, completar el último par con guión bajo.
#Ejemplo: "Un ejemplar" → ["Un", " e", "je", "mp", "la", "r_"].

cadena = "Un autito"
pares = []

for i in range(0, len(cadena), 2):
    par = cadena[i : i + 2]
    if len(par) == 1:
        par = par + "_"
    pares.append(par)

print(pares)

# Martu: Rehacer. La lógica está bien, pero recordá que tenés que resolver los ocho ejercicios usando funciones...