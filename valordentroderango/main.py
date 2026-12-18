valor = int(input('escribe el valor: '))
valorminimo = 0
valormaximo = 5
dentrorango = (valor >= valorminimo) and (valor <= valormaximo)
if dentrorango:
    print(f'el valor {valor} esta dentro de rango')
else:
    print(f'el valor {valor} esta fuera de rango')