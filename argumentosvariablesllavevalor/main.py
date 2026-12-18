def listarterminos(**terminos):
    for llave, valor in terminos.items():
        print(f'{llave}: {valor}')
listarterminos(IDE='Integrated Developement Environment', PK='Primary Key')
listarterminos(DBMS='Database Management System')