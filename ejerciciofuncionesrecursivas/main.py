def imprimir(numero):
    if numero >= 1:
        print(numero)
        imprimir(numero-1)
    elif numero == 0:
        return
    elif numero < 0:
        print('valor incorrecto...')
imprimir(5)