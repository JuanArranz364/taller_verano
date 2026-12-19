#Dada una lista y un número entero positivo N, desplazar los primeros N elementos al final de la lista. El valor de N es menor a la longitud de la lista.

lista = [10, 20, 30, 40, 50]
n = 3

for _ in range(n):
    elemento = lista.pop(0)
    lista.append(elemento)

print(lista)

# Martu: Impecable!
