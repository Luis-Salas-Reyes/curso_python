# set
planetas = {'marte', 'jupiter', 'venus'}
print(planetas)
# largo
print(len(planetas))
# revisar si un elemento esta presente
print('marte' in planetas)
# agregar un elemento
planetas.add('tierra')
print(planetas)
# no se puede duplicar elementos
planetas.add('tierra')
print(planetas)
# no se pueden duplicar elementos
planetas.add('tierra')
print(planetas)
# eliminar elementos posiblemente arrojando un error
planetas.remove('tierra')
print(planetas)
# eliminar elemento sin arrojar error
planetas.discard('jupiters')
print(planetas)
# limpiar set
planetas.clear()
print(planetas)
# eliminar el set
del planetas
print(planetas)