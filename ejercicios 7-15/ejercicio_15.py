#Un robot explora un terreno representado por un diccionario cuyas claves son tuplas de coordenadas (x, y) y cuyos valores indican el 
# contenido de cada posición. mapa = {(0, 0): "libre",(1, 0): "obstaculo",(2, 0): "libre",(0, 1): "victima",(1, 1): "libre"}

mapa = {
    (0, 0): "libre",
    (1, 0): "obstaculo",
    (2, 0): "libre",
    (0, 1): "victima",
    (1, 1): "libre",
}

posición = (0, 0)
desplazamiento = (1, 0)

x, y = posición
dx, dy = desplazamiento
destino = (x + dx, y + dy)

print("Destino:", destino)

if destino in mapa:
    print("Pertenece a la zona explorada")
    print("Contenido:", mapa[destino])
else:
    print("No pertenece a la zona explorada")


# Martu: Bien, aunque te faltaría agregar si es posible desplazarse al punto de destino (post. cálculo del despl.)... TODO: Poner
# el enunciado completo pliiiis :)

#correccion

dest_x, dest_y = destino
distancia = abs(dest_x - x) + abs(dest_y - y)
alcance_maximo = 10

if distancia <= alcance_maximo:
    print("Es posible desplazarse al punto de destino")
else:
    print("No es posible desplazarse al punto de destino")

# Martu: Me refería a que si el destino tiene un obstáculo, no se podría desplazar allí, aunque esté dentro del alcance máximo... :)
