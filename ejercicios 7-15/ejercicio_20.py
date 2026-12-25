#Dados tres números que representan las longitudes de los lados de un triángulo, determinar si:
#No forman un triángulo válido.
#Forman un triángulo equilátero.
#Forman un triángulo isósceles.
#Forman un triángulo escaleno. Recordar que cada lado debe ser menor que la suma de los otros dos y mayor que cero.

a, b, c = 10, 6, 5

es_valido = (
    a > 0 and b > 0 and c > 0
    and a < b + c
    and b < a + c
    and c < a + b
)

if not es_valido:
    print("No forman un triángulo válido")
elif a == b == c:
    print("Forman un triángulo equilátero")
elif a == b or a == c or b == c:
    print("Forman un triángulo isósceles")
else:
    print("Forman un triángulo escaleno")

# Martu: Excelente!!