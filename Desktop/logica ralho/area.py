#calculando área
r = float(input('defina o valor do raio:  '))
def areacirculo(raio):
    pi = 3.141592
    area = pi * (raio*raio)
    return area
a = areacirculo(r)
print(f'{a:.1F}')

h = float(input('defina o valor da altura:  '))
altura = h
def areacilindro(h, r): 
    areacirculo(raio) * h
    return areacirculo
print(f'O valor da soma é:{a*h:.2F}')

