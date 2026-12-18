class VolumenCubo:
    def __init__(self, ancho, alto, profundo):
        self.ancho = ancho
        self.alto = alto
        self.profundo = profundo
    def cubo(self):
        return self.ancho* self.alto* self.profundo
ancho = int(input('proporciona el ancho: '))
alto = int(input('proporciona el alto: '))
profundo = int(input('proporciona el profundo: '))
VolumenCubo1 = VolumenCubo(ancho,alto,profundo)
print(f'el volumen del cubo es: {VolumenCubo1.cubo()}')