# Dada una cadena, devolver la cantidad de . que tiene al comienzo la cadena.
# Ejemplo: ".....casa" -> 5

def contar_puntos_al_principio(cadena):
    cantidad = 0
    for caracter in cadena:
        if caracter == ".":
            cantidad += 1
        else:
            break
    return cantidad


cadena = ".....casa"
print(contar_puntos_al_principio(cadena))


# Martu: Rehacer. Lo mismo que en el ejercicio anterior; la lógica está bien, pero recordá que tenés que 
# resolver los ocho ejercicios usando funciones... :)

# Martu: :)