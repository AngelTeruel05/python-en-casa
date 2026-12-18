
def sumatorio(n: int) -> int:
    total = 0
    for i in range(1, n+1):
        total += i
    return total


NVDA = 156.20
SONY = 24.16
BMW = 58.12
EURO_DOLAR = 1.1
EURO_LIBRA = 0.83

def convertir_acciones(compania, acciones, moneda):
    if not isinstance(compania, str):
        raise TypeError("La compania debe ser un string")
    if not isinstance(acciones, int) or isinstance(acciones, bool):
        raise TypeError("Las acciones deben ser un entero")
    if not isinstance(moneda, str):
        raise TypeError("La moneda debe ser un string")

    moneda = moneda.upper()
    compania = compania.upper()
    resultado = 0

    if compania == "NVDA":
        resultado = acciones * NVDA
    elif compania == "SONY":
        resultado = acciones * SONY
    elif compania == "BMW":
        resultado = acciones * BMW
    else:
        raise ValueError("Compañia no valida")

    if moneda == "EURO":
        pass
    elif moneda == "DOLAR":
        resultado = resultado * EURO_DOLAR
    elif moneda == "LIBRA":
        resultado = resultado * EURO_LIBRA
    else:
        raise ValueError("Moneda no valida")

    return round(resultado,2)

def sumatorio(n : int) -> int:
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("Solo se aceptan enteros")
    if n < 0:
        raise ValueError("El número debe ser igual o superior a cero")
    sumatorio = 0
    for i in range(1,n+1):
        sumatorio += i
    return sumatorio

def factorial(n : int) -> int:
    factorial = 1
    for i in range(1,n+1):
        factorial *= i
    return factorial

class Jarra:
    def __init__ (self, capacidad, contenido = 0):
        if not isinstance(capacidad,int) or isinstance(capacidad, bool):
            raise TypeError("La capacidad debe de ser un entero")
        if not isinstance(contenido,int) or isinstance(contenido, bool):
            raise TypeError("El contenido debe de ser un entero")      
        if capacidad <= 0:
            raise ValueError("La capacidad debe ser superior a 0")
        if contenido < 0:
            raise ValueError("El contenido debe ser igual o superior a 0")
        self.capacidad = capacidad
        self.contenido = contenido
        if self.contenido > self.capacidad:
            self.contenido = self.capacidad

    def llenar (self):
        self.contenido = self.capacidad

    def vaciar (self):
        self.contenido = 0

    def servir (self, cantidad):
        if cantidad > self.contenido:
            raise ValueError("La jarra no tiene suficiente cantidad")
        self.contenido -= cantidad

    def llenar_desde (self, jarra : Jarra):
        if jarra.contenido <= (self.capacidad - self.contenido):
            self.contenido += jarra.contenido
            jarra.vaciar()
        elif jarra.contenido > (self.capacidad - self.contenido):
            jarra.contenido -= (self.capacidad - self.contenido)
            self.llenar()

    def __str__ (self):
        return f"Capacidad: {self.capacidad} | Contenido: {self.contenido}"

class CuentaBancaria:
    def __init__ (self, titular, saldo = 0.0):
        if not isinstance(titular, str):
            raise TypeError("El titular debe ser un string")
        if not isinstance(saldo, float):
            raise TypeError("El saldo debe ser un float")
        if saldo < 0:
            raise ValueError("El saldo debe ser igual o superior a cero")
        self.titular = titular
        self.saldo = saldo

    def depositar (self, cantidad):
        if cantidad < 0:
            raise ValueError("La cantidad debe ser igual o superior a cero")
        self.saldo += cantidad

    def retirar (self, cantidad):
        if cantidad < 0:
            raise ValueError("La cantidad debe ser igual o superior a cero")
        elif cantidad > self.saldo:
            raise ValueError("La cantidad no puede ser superior al saldo")
        self.saldo -= cantidad

    def __str__ (self):
        return f"Cuenta de {self.titular} | Saldo = {self.saldo}"
    

from abc import ABC, abstractmethod


class Empleado(ABC):

    def __init__(self, id_empleado, nombre, salario_base=0.0):

        if not isinstance(id_empleado, int) or isinstance(id_empleado, bool):
            raise TypeError("El id_empleado debe ser un numero entero")

        if not isinstance(nombre, str):
            raise TypeError("El nombre debe ser un string")

        if nombre == "":
            raise ValueError("El nombre no puede estar vacio")

        if not isinstance(salario_base, (int, float)):
            raise TypeError("El salario debe ser numerico")

        if salario_base < 0:
            raise ValueError("El salario no puede ser negativo")

        self.id_empleado = id_empleado
        self.nombre = nombre
        self.salario_base = salario_base

    @abstractmethod
    def calcular_salario(self):
        pass

    @abstractmethod
    def obtener_rol(self):
        pass


class EmpleadoTiempoCompleto(Empleado):

    def __init__(self, id_empleado, nombre, salario_base, bono_fijo=100):

        super().__init__(id_empleado, nombre, salario_base)

        if not isinstance(bono_fijo, (int, float)):
            raise TypeError("El bono debe ser numerico")

        if bono_fijo < 0:
            raise ValueError("El bono no puede ser negativo")

        self.bono_fijo = bono_fijo

    def calcular_salario(self):
        return self.salario_base + self.bono_fijo

    def obtener_rol(self):
        return "Tiempo Completo"


class EmpleadoTiempoParcial(Empleado):

    def __init__(self, id_empleado, nombre, horas, salario_hora):

        super().__init__(id_empleado, nombre)

        if not isinstance(horas, (int, float)):
            raise TypeError("Las horas deben ser numericas")

        if not isinstance(salario_hora, (int, float)):
            raise TypeError("El salario por hora debe ser numerico")

        if horas < 0:
            raise ValueError("Las horas no pueden ser negativas")

        if salario_hora < 0:
            raise ValueError("El salario por hora no puede ser negativo")

        self.horas = horas
        self.salario_hora = salario_hora

    def calcular_salario(self):
        return self.horas * self.salario_hora

    def obtener_rol(self):
        return "Tiempo Parcial"


class Gerente(Empleado):

    def __init__(self, id_empleado, nombre, salario_base,
                 empleados_a_cargo=0, comision_por_empleado=50):

        super().__init__(id_empleado, nombre, salario_base)

        if not isinstance(empleados_a_cargo, int) or isinstance(empleados_a_cargo, bool):
            raise TypeError("Los empleados a cargo deben ser un entero")

        if not isinstance(comision_por_empleado, (int, float)):
            raise TypeError("La comision debe ser numerica")

        if empleados_a_cargo < 0:
            raise ValueError("Los empleados a cargo no pueden ser negativos")

        if comision_por_empleado < 0:
            raise ValueError("La comision no puede ser negativa")

        self.empleados_a_cargo = empleados_a_cargo
        self.comision_por_empleado = comision_por_empleado

    def calcular_salario(self):
        return self.salario_base + (self.empleados_a_cargo * self.comision_por_empleado)

    def obtener_rol(self):
        return "Gerente"
