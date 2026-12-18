class vehiculo:
    def __init__(self, color, ruedas):
        self.color = color
        self.ruedas = ruedas
    def __str__(self):
        return f'color: {self.color}, ruedas: {self.ruedas}'
vehiculo1 = vehiculo('rojo', 4)
print(vehiculo1)

class auto(vehiculo):
    def __init__(self, color, ruedas, velocidad):
        super().__init__(color, ruedas)
        self.velocidad = velocidad
    def __str__(self):
        return f'{super().__str__()}, velocidad: {self.velocidad} KM/H'

class bicicleta(vehiculo):
    def __init__(self, color, ruedas, tipo):
        super().__init__(color, ruedas)
        self.tipo = tipo
    def __str__(self):
        return f'{super().__str__()}, velocidad: {self.tipo}'

vehiculo1 = bicicleta('rojo', 4, 'montaña')
print(vehiculo1)