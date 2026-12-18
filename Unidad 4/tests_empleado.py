from libreria import EmpleadoTiempoCompleto, Empleado, EmpleadoTiempoParcial, Gerente
import pytest

"""
EMPLEADO
"""

def test_empleado_abstracto():
    with pytest.raises(TypeError):
        Empleado(1, "Juan", 1500)


def test_id_tipo_error():
    with pytest.raises(TypeError, match="El id_empleado debe ser un numero entero"):
        EmpleadoTiempoCompleto("Juan", "Pedro", 1500)


def test_id_bool_error():
    with pytest.raises(TypeError, match="El id_empleado debe ser un numero entero"):
        EmpleadoTiempoCompleto(True, "Pedro", 1500)


def test_nombre_tipo_error():
    with pytest.raises(TypeError, match="El nombre debe ser un string"):
        EmpleadoTiempoCompleto(1, 123, 1500)


def test_nombre_vacio_error():
    with pytest.raises(ValueError, match="El nombre no puede estar vacio"):
        EmpleadoTiempoCompleto(1, "", 1500)


def test_salario_tipo_error():
    with pytest.raises(TypeError, match="El salario debe ser numerico"):
        EmpleadoTiempoCompleto(1, "Juan", "1500")


def test_salario_negativo_error():
    with pytest.raises(ValueError, match="El salario no puede ser negativo"):
        EmpleadoTiempoCompleto(1, "Juan", -1500)


"""
EMPLEADO TIEMPO COMPLETO
"""
def test_calcular_salario_completo():
    empleado = EmpleadoTiempoCompleto(1, "Juan", 1500, 100)
    assert empleado.calcular_salario() == 1600


def test_calcular_salario_bono_predeterminado():
    empleado = EmpleadoTiempoCompleto(1, "Juan", 1500)
    assert empleado.calcular_salario() == 1600


def test_obtener_rol_completo():
    empleado = EmpleadoTiempoCompleto(1, "Juan", 1500)
    assert empleado.obtener_rol() == "Tiempo Completo"


def test_bono_tipo_error():
    with pytest.raises(TypeError, match="El bono debe ser numerico"):
        EmpleadoTiempoCompleto(1, "Juan", 1500, "100")


def test_bono_negativo_error():
    with pytest.raises(ValueError, match="El bono no puede ser negativo"):
        EmpleadoTiempoCompleto(1, "Juan", 1500, -100)

"""
EMPLEADO TIEMPO PARCIAL
"""

def test_calcular_salario_parcial():
    empleado = EmpleadoTiempoParcial(2, "Pedro", 20, 10)
    assert empleado.calcular_salario() == 200


def test_obtener_rol_parcial():
    empleado = EmpleadoTiempoParcial(2, "Pedro", 20, 10)
    assert empleado.obtener_rol() == "Tiempo Parcial"


def test_horas_tipo_error():
    with pytest.raises(TypeError, match="Las horas deben ser numericas"):
        EmpleadoTiempoParcial(2, "Pedro", "20", 10)


def test_horas_negativas_error():
    with pytest.raises(ValueError, match="Las horas no pueden ser negativas"):
        EmpleadoTiempoParcial(2, "Pedro", -20, 10)


def test_salario_hora_tipo_error():
    with pytest.raises(TypeError, match="El salario por hora debe ser numerico"):
        EmpleadoTiempoParcial(2, "Pedro", 20, "10")


def test_salario_hora_negativo_error():
    with pytest.raises(ValueError, match="El salario por hora no puede ser negativo"):
        EmpleadoTiempoParcial(2, "Pedro", 20, -10)


"""
GERENTE
"""

def test_calcular_salario_gerente():
    gerente = Gerente(3, "Ana", 2000, 5, 50)
    assert gerente.calcular_salario() == 2250


def test_obtener_rol_gerente():
    gerente = Gerente(3, "Ana", 2000)
    assert gerente.obtener_rol() == "Gerente"


def test_empleados_cargo_tipo_error():
    with pytest.raises(TypeError, match="Los empleados a cargo deben ser un entero"):
        Gerente(3, "Ana", 2000, "5", 50)


def test_empleados_cargo_bool_error():
    with pytest.raises(TypeError, match="Los empleados a cargo deben ser un entero"):
        Gerente(3, "Ana", 2000, True, 50)


def test_empleados_cargo_negativo_error():
    with pytest.raises(ValueError, match="Los empleados a cargo no pueden ser negativos"):
        Gerente(3, "Ana", 2000, -5, 50)


def test_comision_tipo_error():
    with pytest.raises(TypeError, match="La comision debe ser numerica"):
        Gerente(3, "Ana", 2000, 5, "50")


def test_comision_negativa_error():
    with pytest.raises(ValueError, match="La comision no puede ser negativa"):
        Gerente(3, "Ana", 2000, 5, -50)