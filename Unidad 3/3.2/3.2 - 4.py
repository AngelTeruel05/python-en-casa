from abc import ABC, abstractmethod


class Tarjeta:
    def __init__(self, titular, saldo = 0):
        self.titular = titular
        self.saldo = saldo

    def pagar(self, cantidad):
        if self.saldo - cantidad < 0:
            raise Exception("No tienes saldo suficiente")
        else:
            self.saldo -= cantidad

    def recibir_ingreso(self, cantidad):
        self.saldo += cantidad


# Clase TarjetaCredito (hereda de Tarjeta)
class TarjetaCredito(Tarjeta):

    def __init__(self, titular, saldo=0, deuda_acumulada=0, limite_credito=1000):
        super().__init__(titular, saldo)
        self.deuda_acumulada = deuda_acumulada
        self.limite_credito = limite_credito

    def posponer_pago(self, cantidad):
        if self.deuda_acumulada + cantidad > self.limite_credito:
            raise Exception("Has superado el límite de crédito")
        else:
            self.deuda_acumulada += cantidad

    def pagar_deudas(self):
        if self.saldo < self.deuda_acumulada:
            raise Exception("No tienes saldo suficiente para pagar las deudas")
        else:
            self.saldo -= self.deuda_acumulada
            self.deuda_acumulada = 0


# Crear una tarjeta normal
tarjeta1 = Tarjeta("Juan", 500)

tarjeta1.pagar(100)
print("Saldo tarjeta:", tarjeta1.saldo)

tarjeta1.recibir_ingreso(200)
print("Saldo tarjeta:", tarjeta1.saldo)


# Crear una tarjeta de crédito
tarjeta2 = TarjetaCredito("Pedro", 1000, 0, 2000)

tarjeta2.posponer_pago(500)
tarjeta2.posponer_pago(300)

print("Saldo:", tarjeta2.saldo)
print("Deuda:", tarjeta2.deuda_acumulada)

tarjeta2.pagar_deudas()

print("Saldo después de pagar:", tarjeta2.saldo)
print("Deuda después de pagar:", tarjeta2.deuda_acumulada)