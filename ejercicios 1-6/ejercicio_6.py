# Dada una lista, imprimirla al reves.
lista = [1, 2, 3, 4, 5]
lista_invertida = lista[::-1]
print("Lista al revés (slicing):", lista_invertida)
# Metodo incorporado de las listas: .reverse() modifica la lista original en el lugar
lista.reverse()
print("Lista al revés (.reverse()):", lista)
