import pytest
from libreria import convertir_acciones

@pytest.mark.parametrize("compania, acciones, moneda, resultado_esperado", [
    ("nvda", 10, "euro", 1562.0),
    ("NVDA", 10, "euro", 1562.0),
    ("sony", 5, "dolar", 132.88),
    ("SONY", 5, "dolar", 132.88),
    ("BMW",20,"libra",964.79),
    ("bmw",20,"libra",964.79)
])
def test_convertir_acciones(compania, acciones, moneda, resultado_esperado):
    resultado_obtenido = convertir_acciones(compania, acciones, moneda)
    assert resultado_obtenido == resultado_esperado


@pytest.mark.parametrize("compania, acciones, moneda, error, texto", [
    (1, 5, "EURO", TypeError, "La compania debe ser un string"),
    ("NVDA", "hola", "DOLAR", TypeError, "Las acciones deben ser un entero"),
    ("NVDA", 5, 4, TypeError, "La moneda debe ser un string"),
    ("MANOLO", 5, "DOLAR", ValueError, "Compañia no valida"),
    ("NVDA",5, "PACO", ValueError, "Moneda no valida")
])

def test_convertir_acciones_errores(compania, acciones, moneda, error, texto):
    with pytest.raises(error, match=texto):
        convertir_acciones(compania, acciones, moneda)



