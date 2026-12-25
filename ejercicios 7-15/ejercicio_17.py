#dada una lista de mediciones de distnacia realizadas por un robot, generar una nueva lista que contenga las diferencias entre cada medicion y la anterior

mediciones = [100, 85, 70, 75, 50]
diferencias = []

for i in range(1, len(mediciones)):
    diferencias.append(mediciones[i] - mediciones[i - 1])

    print(diferencias)

# Martu: La lógica está bien, pero deberías terminar imprimiendo la lista de diferencias, no las mediciones... :) (TODO)

# Martu: Perfecto! Solo acordate de sacar el print de la lista de diferencias fuera del for para que se imprima una sola vez.