import math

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