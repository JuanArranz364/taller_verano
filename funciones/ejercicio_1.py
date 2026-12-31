# Dada una cadena, devolver una lista dividiendo la cadena en subcadenas de dos caracteres.
# Ejemplo: "Un ejemplar" -> ["Un", " e", "je", "mp", "la", "r_"].


def dividir_en_pares_relleno_previo(cadena):
    if len(cadena) % 2 == 1:
        cadena = cadena + "_"

    inicio = 0
    lista = []

    while inicio < len(cadena):
        lista.append(cadena[inicio : inicio + 2])
        inicio += 2

    return lista


cad = "Un autito"
print(dividir_en_pares_relleno_previo(cad))


# Martu: Rehacer. La lógica está bien, pero recordá que tenés que resolver los ocho ejercicios usando funciones...
#perdon por tardar ando con problmas familiares y no puedo ver el git aveces :)

# Martu: Excelente!! No hay problema, cualquier problema que tengas, avisanos a mí o a Gonzalo... :)