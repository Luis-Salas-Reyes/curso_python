nombres = ['juan','karla','ricardo', 'maria']
# imprimir la lista nombres
print(nombres)
# acceder a los elementos de una lista
print(nombres[0])
print(nombres[1])
# accerder a los elementos de manera inversa
print(nombres[-1])
print(nombres[-2])
print(nombres[0:2]) # sin incluir eindice 2
print(nombres[:3])
# desde e indice indicado hasta el final
print(nombres[0:])
# cambias un valor
nombres[3] = 'ivone'
print(nombres)
for nombre in nombres:
    print(nombre)
else:
    print('no existe mas nombres en la lista')

    
# preguntar el largo de una lista
print(len(nombres))
# agregar un elemento
nombres.append('lorenzo')
print(nombres)
# insertar un elemento en un indice en espesifico
nombres.insert(1,'octavio')
print(nombres)
# remover un elemento
nombres.remove('octavio')
print(nombres)
# remover el ultimo valor agregado
nombres.pop()
print(nombres)
# eliminar un indice
del nombres[0]
print(nombres)
# limpiar la lista
nombres.clear()
print(nombres)
# borrar la lista por completo
del nombres
print(nombres)