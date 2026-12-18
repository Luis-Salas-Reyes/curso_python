"""
class Persona:
    def __init__(self):
        self.nombre = 'Juan'
        self.apellido = 'Perez'
        self.edad = 28
persona1 = Persona()
print(persona1.nombre)
print(persona1.apellido)
print(persona1.edad)
"""


"""
class Persona:
    def __init__(self, nombre, apellido, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
persona1 = Persona('Juan', 'Pereza', 28)
print(persona1.nombre)
print(persona1.apellido)
print(persona1.edad)
"""


"""
class Persona:
    def __init__(self, nombre, apellido, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
Persona1 = Persona('Juan', 'Pereza', 28)
print(f'objeto persona 1: {Persona1.nombre} {Persona1.apellido} {Persona1.edad}')

Persona1.nombre ='Juan Carlos'
Persona1.apellido='juarez'
Persona1.edad = 25
print(f'objeto persona 1: {Persona1.nombre} {Persona1.apellido} {Persona1.edad}')

Persona2 = Persona('Karla', 'Gomez', 30)
print(f'objeto persona 2: {Persona2.nombre} {Persona2.apellido} {Persona2.edad}')
"""


"""
class Persona:
    def __init__(self, nombre, apellido, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
    def mostrar_detalle(self):
        print(f'persona:{self.nombre} {self.apellido} {self.edad}')
Persona1 = Persona('Juan', 'Pereza', 28)
Persona1.mostrar_detalle()
Persona2 = Persona('Karla', 'Gomez', 30)
Persona2.mostrar_detalle()
"""
"""
class Persona:
    def __init__(self, nombre, apellido, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
    def mostrar_detalle(self):
        print(f'persona:{self.nombre} {self.apellido} {self.edad}')
Persona1 = Persona('Juan', 'Pereza', 28)
Persona1.mostrar_detalle()
#Persona.mostrar_detalle(Persona)
Persona1.telefono = '55441122'
print(Persona1.telefono)
Persona2 = Persona('Karla', 'Gomez', 30)
Persona2.mostrar_detalle()
"""
"""
class Persona:
    def __init__(self, nombre, apellido, edad, *valores, **terminos):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.valores = valores
        self.terminos = terminos
    def mostrar_detalle(self):
        print(f'persona:{self.nombre} {self.apellido} {self.edad} {self.valores} {self.terminos}')
Persona1 = Persona('Juan', 'Pereza', 28, '44553322', 2,3,5, m='manzana', p='pera')
Persona1.mostrar_detalle()

Persona2 = Persona('Karla', 'Gomez', 30)
Persona2.mostrar_detalle()
"""
"""
class Persona:
    def __init__(self, nombre, apellido, edad):
        self._nombre = nombre
        self.apellido = apellido
        self.edad = edad
    def mostrar_detalle(self):
        print(f'persona:{self._nombre} {self.apellido} {self.edad}')
Persona1 = Persona('Juan', 'Perez', 28,)
Persona1._nombre= 'Juan Carlos'
Persona1.mostrar_detalle()
"""
class Persona:
    def __init__(self, nombre, apellido, edad):
        self._nombre = nombre
        self._apellido = apellido
        self._edad = edad
    @property
    def nombre(self):
        return self._nombre
    @nombre.setter
    def nombre(self, nombre):
        self._nombre = nombre
    @property
    def apellido(self):
        return self._apellido
    @apellido.setter
    def apellido(self, apellido):
        self._apellido = apellido
    @property
    def edad(self):
        return self._edad
    @edad.setter
    def edad(self, edad):
        self._edad = edad
    def mostrar_detalle(self):
        print(f'persona: {self._nombre} {self._apellido} {self._edad}')
    def __del__(self):
        print(f'Persona: {self._nombre} {self._apellido}')
if __name__ == '__main__':
    Persona1 = Persona('Juan', 'Perez', 28,)
    Persona1.nombre = 'Juan Carlos'
    Persona1.apellido = 'Lara'
    Persona1.edad = 30
    Persona1.mostrar_detalle()
# no hacer
#Persona1.nombre = 'cambio'
#print(Persona1._nombre)