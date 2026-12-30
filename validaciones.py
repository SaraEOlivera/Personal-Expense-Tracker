import math
from datetime import date

def tiene_letras(texto):
    for letra in texto:
        if letra.isalpha():
            return True
        else:
            return False

def importe_invalido(importe):
    if not math.isfinite(importe) or importe <= 0:
        return True
    else:
        return False

def devolver_fechas_limite():
    maxima = date.today()
    year_max = maxima.year
    year_anterior = year_max - 1
    minima = date(year_anterior, 1, 1)
    return minima, maxima

def fecha_valida(fecha):
    pass
    

