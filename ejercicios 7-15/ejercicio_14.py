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