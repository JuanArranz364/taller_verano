# Dado un conjunto de números, y un número aparte, devolver cuál es el número del conjunto más cercano al dado.
# Ejemplo: {4, 6, 12, 15, 22}, 9 -> 6 (podría haber devuelto 12 también).


def mas_cercano(conjunto, objetivo):
    cercano = None
    menor_distancia = None

    for num in conjunto:
        distancia = abs(num - objetivo)
        if menor_distancia is None or distancia < menor_distancia:
            menor_distancia = distancia
            cercano = num

    return cercano


numeros = {4, 6, 12, 15, 22}
objetivo = 100
print(mas_cercano(numeros, objetivo))


# Martu: Rehacer. Idem de los ejercicios anteriores!!!

# Martu: Bien!