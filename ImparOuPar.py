import random

numero = random.randint(1, 10)
n = int(input('Diga o seu valor: '))
e = str(input('Vai dar Par ou vai dar Impar? [PAR/IMPAR] ')).upper()
s = n + numero
resultado = ''
contador = 1
if s % 2 == 0:
    resultado = 'PAR'

else:
    resultado = 'IMPAR'
while resultado == e:
    contador += 1
    print(f'Voce jogou {n} e o computador {numero}. Total de {s} DEU {e}')
    numero = random.randint(1, 10)
    n = int(input('Diga o seu valor: '))
    e = str(input('Vai dar Par ou vai dar Impar? [PAR/IMPAR] ')).upper()
    s = n + numero
    resultado = ''
    contador = 1
    if s % 2 == 0:
        resultado = 'PAR'

    else:
        resultado = 'IMPAR'
    if resultado != e:
        print(f'Voce jogou {n} e o computador {numero}. Total de {s} DEU {resultado}... VOCE PERDEU!!')