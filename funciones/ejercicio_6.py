#Dada una cadena, devolver la cantidad de dígitos que hay en la cadena. "Acá tenemos 2 dígitos"->1
texto = "Acá tenemos 2 dígitos"

def contar_digitos(texto):
    cantidad = 0
    for caracter in texto:
        if caracter.isdigit():
            cantidad = cantidad + 1
    return cantidad


texto = "Acá tenemos 2 dígitos"
print(contar_digitos(texto))


# Martu: Rehacer. Recordá que tenés que resolver los ocho ejercicios usando funciones!

# Martu: Perfecto!