from  Cuadrado import cuadrado
from  Regtangulo import Rectangulo

print('Creacion objeto cuadrado'.center(50,'-'))
cuadrado1 = cuadrado(5, 'rojo')
print(f'calculo area cuadrado: {cuadrado1.calcular_area()}')
print(cuadrado1)

print('Creacion objeto regtangulo'.center(50,'-'))
regtangulo1 = Rectangulo(3, 8, 'verde')
print(f'calculo area rectangulo: {regtangulo1.calcular_area()}')
print(regtangulo1)