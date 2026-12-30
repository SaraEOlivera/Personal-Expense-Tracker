import math
from datetime import date, datetime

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

def fecha_invalida(fecha):
    minima, maxima = devolver_fechas_limite()
   
    if fecha < minima or fecha >= maxima:
        return True
    else:
        return False

def str_a_fecha(fecha):
    try:
        formato_fecha = datetime.strptime(fecha, "%Y-%m-%d")
        return formato_fecha.date()
    except ValueError:
        return None
