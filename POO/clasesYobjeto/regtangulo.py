class regtangulo:
    def __init__(self, altura,ancho):
        self.altura = altura
        self.ancho = ancho
    def area(self):
        return self.altura * self.ancho


altura = int(input('proporcina la altura: '))
ancho = int(input('proporciona el ancho: '))
regtangulo1 = regtangulo(altura,ancho)
print(f'el area del regtangula es: {regtangulo1.area()}')