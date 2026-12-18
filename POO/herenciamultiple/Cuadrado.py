from figuraGeometrica import figurageometrica
from color import color

class cuadrado(figurageometrica, color):
    def __init__(self, lado, color1):
        figurageometrica.__init__(self, lado, lado)
        color.__init__(self, color1)
    def calcular_area(self):
        return self.alto * self.ancho
    def __str__(self):
        return f'{figurageometrica.__str__(self)} {color.__str__(self)}'
