# definir una tupla
frutas = ('naraja', 'platanos', 'guayaba')
print(frutas)
# saber el largo
print(len(frutas))
# acceder a un elemento
print(frutas[0])
# navegacion inversa
print(frutas[-1])
# acceder a un rango
print(frutas[0:1])# sin incluir el ultimo indice
# recorrer elementos
for fruta in frutas:
    print(fruta, end=' ')
# cambiar valor tupla
# frutas[0] = 'pera'
frutasLista = list(frutas)
frutasLista[0] = 'pera'
frutas = tuple(frutasLista)
print('\n', frutas)
#eliminar la tupla
del frutas
print(frutas)