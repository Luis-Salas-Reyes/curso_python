def CaF (celsius):
    return (celsius * 9 / 5) + 32
def FaC (fahrenheit):
    return (fahrenheit-32)*5/9
decicion = int(input('Grados celcius a fahrenheit presione 1. Grados fahrenheit a celcius presione 2: '))
# de celcius a fahrenheit
if decicion == 1:
    celsius = float(input('proporcione los grados celcius: '))
    CaF(celsius)
    print(f'son {CaF(celsius):.2f}°F')
# de fahrenheit a celcius
elif decicion == 2:
    fahrenheit = float(input('proporcione los grados fahrenheit: '))
    FaC(fahrenheit)
    print(f'son {FaC(fahrenheit):.2f}°C')
elif decicion >= 3:
    print('valor incorrecto')