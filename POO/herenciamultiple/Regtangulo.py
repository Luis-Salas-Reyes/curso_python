from figuraGeometrica import figurageometrica
from color import color

class Rectangulo(figurageometrica, color):
    def __init__(self, ancho, alto, color1):
        figurageometrica.__init__(self, ancho, alto)
        color.__init__(self, color1)
    def calcular_area(self):
        return self.alto*self.ancho
    def __str__(self):
        return f'{figurageometrica.__str__(self)} {color.__str__(self)}'