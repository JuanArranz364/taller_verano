#Dada una lista, el primer elemento debe pasar al final. Si la lista está vacía o tiene un único elemento, debe quedar igual.
lista = [1, 2, 3, 4, 5]

if len(lista) > 1:
    lista.append(lista.pop(0))

print("Lista resultante:", lista)

# Martu: Excelente!!