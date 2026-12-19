#dada una cadena, armar una nueva poniendo primero los caracteres de posiciones pares y después los de posiciones impares

texto = "ABCDEF"

cifrada = texto[::2] + texto[1::2]

mitad = (len(texto) + 1) // 2
pares_rec = cifrada[:mitad]
impares_rec = cifrada[mitad:]

original = ""
for p, i in zip(pares_rec, impares_rec):
    original += p + i
if len(pares_rec) > len(impares_rec):
    original += pares_rec[-1]

print("Cifrada:", cifrada)
print("Original:", original)

# Martu: Muy bien! Te falta parte del enunciado...