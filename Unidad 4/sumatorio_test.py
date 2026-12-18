import pytest 
from libreria import sumatorio

def test_sumatorio_de_0():
    entrada = 0
    resultado_esperado = 0
    resultado_obtenido = sumatorio(0)
    assert resultado_obtenido == resultado_esperado

def test_sumatorio_de_5():
    entrada = 5
    resultado_esperado = 15
    resultado_obtenido = sumatorio(5)
    assert resultado_obtenido == resultado_esperado


"""
TEST DE EXCEPCIONES
"""
def sumatorio(n: int) -> int:
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("El valor debe ser un número entero")
    if n < 0:
        raise ValueError("El número debe ser mayor o igual a cero")
    total = 0
    for i in range(1, n+1):
        total += i
    return total

def test_sumatorio_con_menos_uno_lanza_error():
    with pytest.raises(ValueError):
        sumatorio(-1)


@pytest.mark.parametrize("n, esperado", [
    (0,0),
    (1,1),
    (2,3),
    (5,15),
    (100,5050)
])

def test_sumatorio_parametrizado(n,esperado):
    assert sumatorio(n) == esperado


"""
Esto dara correcto porque lanza la excepcion esperada
"""
@pytest.mark.parametrize("n, error, mensaje", [
    ("hola", TypeError, "El valor debe ser un número entero"),
    (-1, ValueError, "El número debe ser mayor o igual a cero")
])
def test_sumatorio_con_menos_uno_lanza_error_2(n, error, mensaje):
    with pytest.raises(error, match=mensaje):
        sumatorio(n)