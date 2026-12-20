#Dadas dos listas con los nombres de los participantes de dos competencias, que pueden contener nombres repetidos, determinar:
#Cuántas personas distintas participaron en total.
#Cuántas participaron en ambas competencias.
#Cuántas participaron en una sola competencia. Ejemplo: soccer = ["Ana", "Juan", "Pedro", "Ana"] rescue = ["Pedro", "Lucía", "Ana", "Sofía"] Resultado: 5 en total, 2 en ambas y 3 en una sola.

soccer = ["Ana", "Juan", "Pedro", "Ana"]
rescue = ["Pedro", "Lucía", "Ana", "Sofía"]

set_soccer = set(soccer)
set_rescue = set(rescue)

total = len(set_soccer | set_rescue)
en_ambas = len(set_soccer & set_rescue)
en_una_sola = len(set_soccer ^ set_rescue)

print(f"{total} en total, {en_ambas} en ambas y {en_una_sola} en una sola")


# Martu: Bien!!

# TODO: Resolver el ejercicio usando bucles... :)

#dejo realizado con bucles

futbol_bucle = ["Ana", "Juan", "Pedro", "Ana"]
rescate_bucle = ["Pedro", "Lucía", "Ana", "Sofía"]

unicos_total = []
for persona in futbol_bucle + rescate_bucle:
    if persona not in unicos_total:
        unicos_total.append(persona)

en_ambas_lista = []
for persona in futbol_bucle:
    if persona in rescate_bucle and persona not in en_ambas_lista:
        en_ambas_lista.append(persona)

en_una_sola_lista = []
for persona in unicos_total:
    esta_en_futbol = persona in futbol_bucle
    esta_en_rescate = persona in rescate_bucle
    if esta_en_futbol != esta_en_rescate:
        en_una_sola_lista.append(persona)

print(
    f"{len(unicos_total)} en total, "
    f"{len(en_ambas_lista)} en ambas y "
    f"{len(en_una_sola_lista)} en una sola"
)

# Martu: Excelente!!!!

