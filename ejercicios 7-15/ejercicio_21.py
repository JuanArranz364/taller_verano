#Un robot tiene tres sensores de distancia: uno frontal, uno izquierdo y uno derecho. Un obstáculo se considera cercano cuando está a menos de 20 cm.
#Generar aleatoriamente para cada sensor un nro entre 1 y 40 (frontal, izquierdo, derecho). Determinar qué acción debe realizar el robot según las siguientes reglas:
#Si no tiene un obstáculo cercano adelante, avanzar.
#Si tiene un obstáculo adelante y ambos lados tienen obstáculo, retroceder.
#Si tiene un obstáculo adelante y ambos lados están libres, girar hacia el lado que tenga mayor distancia. En caso de empate, girar a la derecha.
#Si tiene un obstáculo adelante y sólo uno de los lados está libre, girar hacia ese lado. Ejemplo: frontal = 10 cm, izquierdo = 35 cm, derecho = 60 cm.
#Resultado: "Girar a la derecha".

import random

for i in range(20):
    frontal = random.randint(1, 40)
    izq = random.randint(1, 40)
    der = random.randint(1, 40)

    if frontal >= 20:
        accion = "Avanzar"
    elif izq < 20 and der < 20:
        accion = "Retroceder"
    elif izq >= 20 and der >= 20:
        if der >= izq:
            accion = "Girar a la derecha"
        else:
            accion = "Girar a la izquierda"
    elif izq >= 20:
        accion = "Girar a la izquierda"
    else:
        accion = "Girar a la derecha"

    print(i + 1, frontal, izq, der, "->", accion)

# Martu: Bien!! Como TODO, te invito a que trates de simplificar las condiciones y evitar redundancias en los if-elif-else :)