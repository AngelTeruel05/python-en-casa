from abc import ABC, abstractmethod
import math

class CuerpoGeometrico: 
    @abstractmethod
    def superficie(self):
        pass

    @abstractmethod
    def volumen(self):
        pass


class Cubo:
    def __init__(self, lado = 1):
        self.lado = lado

    def __str__(self):
        return f"Cubo(Lado = {self.lado})"

    def volumen(self):
        return self.lado**3

    def superficie(self):
        return 6*(self.lado ** 2)

class Cilindro:
    def __init__(self,radio=1, altura=1):
        self.radio = radio
        self.altura = altura

    def __str__(self):
        return f"Cilindro(Radio = {self.radio},Altura = {self.altura})"

    def volumen(self):
        return math.pi * (self.radio ** 2) * self.altura

    def superficie(self):
        return 2 * math.pi * self.radio * (self.radio + self.altura)

# 1. Crear un cilindro de radio 2 y altura 4
cilindro = Cilindro(2, 4)

# 2. Crear un cubo de lado 3
cubo = Cubo(3)

# 3. Mostrar superficie y volumen del cubo
print(cubo)
print("Superficie del cubo:", cubo.superficie())
print("Volumen del cubo:", cubo.volumen())

# 4. Mostrar superficie y volumen del cilindro
print(cilindro)
print("Superficie del cilindro:", cilindro.superficie())
print("Volumen del cilindro:", cilindro.volumen())
    