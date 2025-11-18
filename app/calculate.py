# app/calculos.py

def suma(a, b):
    return a + b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("No se puede dividir por cero")
    return a / b
