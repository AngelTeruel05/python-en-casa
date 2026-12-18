import pytest
from libreria import Jarra


"""
CONSTRUCTOR
"""

def test_constructor_parametrizado():
    contenido_esperado = 1000
    jarra = Jarra(1000, 1000)
    assert contenido_esperado == jarra.contenido

def test_constructor_sin_parametros():
    contenido_esperado = 0
    jarra =  Jarra(1000)
    assert contenido_esperado == jarra.contenido

@pytest.mark.parametrize("capacidad, contenido, error, texto", [
    ("hola", 500, TypeError, "La capacidad debe de ser un entero"),
    (500, "hola", TypeError, "El contenido debe de ser un entero"),
    (-2, 200, ValueError, "La capacidad debe ser superior a 0"),
    (1000, -4, ValueError, "El contenido debe ser igual o superior a 0")
])

def test_constructor_errores(capacidad, contenido, error, texto):
    with pytest.raises(error, match=texto):
        Jarra(capacidad, contenido)

"""
LLENAR
"""

def test_llenar():
    contenido_esperado = 1500
    jarra = Jarra(1500)
    jarra.llenar()
    assert contenido_esperado == jarra.contenido

"""
VACIAR
"""

def test_vaciar():
    contenido_esperado = 0
    jarra = Jarra(1500, 1000)
    jarra.vaciar()
    assert contenido_esperado == jarra.contenido

"""
SERVIR
"""
def test_servir():
    contenido_esperado = 200
    jarra = Jarra(500, 500)
    jarra.servir(300)
    assert contenido_esperado == jarra.contenido


def test_servir_error():
    jarra = Jarra(1000, 1000)
    with pytest.raises(ValueError):
        jarra.servir(1001)

@pytest.mark.parametrize("capacidad, contenido, contenido_jarra, esperado_self, esperado_jarra", [
    (1500, 0, 1000, 1000, 0),
    (1500, 1000, 1000, 1500, 500),
    (1500, 500, 500, 1000, 0),
    (1500, 1500, 500, 1500, 500)
])

def test_llenar_desde(capacidad, contenido, contenido_jarra, esperado_self, esperado_jarra):
    jarra1 = Jarra(capacidad)
    jarra2 = Jarra(capacidad)

    jarra1.contenido = contenido
    jarra2.contenido = contenido_jarra

    jarra1.llenar_desde(jarra2)

    assert jarra1.contenido == esperado_self
    assert jarra2.contenido == esperado_jarra


