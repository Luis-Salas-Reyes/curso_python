# definimos nuestra funcion para sumar valores
def sumas(*args):
    resultado = 0
    # iteramos cada elemento
    for valor in args:
        # resultado = resoltado * valor
        resultado += valor
    resultado
# llamada a la funcion
print(sumas(3, 5, 9))