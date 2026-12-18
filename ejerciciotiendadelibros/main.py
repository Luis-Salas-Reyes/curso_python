print('proporcione los siguientes datos del libro:')
nombre = input('proporciona el nombre: ')
id = int(input('proporciona el id: '))
precio = float(input('proporciona el precio: '))
envio = input('indica si el envio es gratuito (True/False): ')
if envio == 'True':
    envio = True
elif envio == 'False':
    envio = False
else:
    envio = 'valor incorrecto, debe escribir True/false'
print(f'''
    nombre: {nombre}
    ID: {id}
    precio: {precio}
    envio gratuito?: {envio}
''')