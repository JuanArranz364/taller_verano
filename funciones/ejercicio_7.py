#Dado un número M y una lista con varios diccionarios de la forma {"prod": "manzana", "pre": 5.5}, devolver una lista con los M productos más caros. 2, [{"prod":"pan", "pre": 100}, {"prod":"arroz", "pre": 50}, {"prod":"leche", "pre": 90}, {"prod":"carne", "pre": 300}] -> [{"prod":"pan", "pre": 100}, {"prod":"carne", "pre": 300}]
def obtener_mas_caros(productos, cantidad):
    restantes = productos[:]
    mas_caros = []

    while len(mas_caros) < cantidad and len(restantes) > 0:
        mayor_idx = 0
        for i in range(1, len(restantes)):
            if restantes[i]["pre"] > restantes[mayor_idx]["pre"]:
                mayor_idx = i
        mas_caros.append(restantes[mayor_idx])
        restantes.pop(mayor_idx)

    return mas_caros

m = 3
productos = [
    {"prod": "pan", "pre": 100},
    {"prod": "arroz", "pre": 50},
    {"prod": "leche", "pre": 90},
    {"prod": "carne", "pre": 300},
]

print(obtener_mas_caros(productos, m))
# Martu: Rehacer. Usar funciones para resolver el ejercicio!!!

# Martu: Bien!