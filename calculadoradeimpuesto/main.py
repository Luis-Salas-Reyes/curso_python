def calculadora (pago_sin_impuesto, impuesto):
    return  pago_sin_impuesto+pago_sin_impuesto*(impuesto/100)
pago_sin_impuesto = float(input('proporcione el pago sin impuesto: '))
impuesto = float(input('proporcione el monto del impuesto: '))
pago_total = calculadora(pago_sin_impuesto, impuesto)
print(f'pago con impuesto: {pago_total}')