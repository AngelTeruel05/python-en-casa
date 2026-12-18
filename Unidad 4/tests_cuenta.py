import pytest 
from libreria import CuentaBancaria

"""
CONSTRUCTOR
"""
def test_constructor_con_saldo():
    saldo_esperado = 1500.0
    cuenta = CuentaBancaria("Juan", 1500.0)
    assert saldo_esperado == cuenta.saldo

def test_constructor_default():
    saldo_esperado = 0.0
    cuenta = CuentaBancaria("Juan")
    assert saldo_esperado == cuenta.saldo

@pytest.mark.parametrize("titular,saldo, error, texto", [
    (1, 1500.0, TypeError, "El titular debe ser un string"),
    ("Juan", "string", TypeError, "El saldo debe ser un float"),
    ("Juan", -50.0, ValueError, "El saldo debe ser igual o superior a cero")

])

def test_constructor_errores(titular, saldo, error, texto):
    with pytest.raises(error, match=texto):
        CuentaBancaria(titular, saldo)

"""
DEPOSITAR
"""
def test_depositar():
    saldo_esperado = 1500.0
    cuenta = CuentaBancaria("Juan", 1000.0)
    cuenta.depositar(500.0)
    assert saldo_esperado == cuenta.saldo

def test_depositar_incorrecto():
    with pytest.raises(ValueError):
        CuentaBancaria("Juan", -5.0)

"""
RETIRAR
"""

def test_retirar():
    saldo_esperado = 1300.0
    cuenta = CuentaBancaria("Juan", 1500.0)
    cuenta.retirar(200.0)
    assert saldo_esperado == cuenta.saldo


@pytest.mark.parametrize("titular, saldo_inicial, cantidad,error, texto",[
    ("Juan",1500.0, -5.0, ValueError, "La cantidad debe ser igual o superior a cero"),
    ("Juan", 1500.0, 1501.0, ValueError, "La cantidad no puede ser superior al saldo")
])

def test_retirar_errores(titular, saldo_inicial, cantidad, error,texto):
    cuenta = CuentaBancaria(titular, saldo_inicial)
    with pytest.raises(error, match=texto):
        cuenta.retirar(cantidad)










