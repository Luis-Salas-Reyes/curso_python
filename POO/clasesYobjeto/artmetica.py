
class Aritmetica:

#clase aritmetica para realizar las operaciones de sumar, restar,etc.

    def __init__(self, operandoA, operandoB):
        self.operandoA = operandoA
        self.operandoB = operandoB
    def sumar(self):
        return self.operandoA + self.operandoB
    def resta(self):
        return self.operandoA - self.operandoB
    def multiplicacion(self):
        return self.operandoA * self.operandoB
    def division(self):
        return self.operandoA / self.operandoB
aritmetica1 = Aritmetica(5,3)
print(f'suma: {aritmetica1.sumar()}')
print(f'resta: {aritmetica1.resta()}')
print(f'multiplicacion: {aritmetica1.multiplicacion()}')
print(f'division: {aritmetica1.division():.2f}')