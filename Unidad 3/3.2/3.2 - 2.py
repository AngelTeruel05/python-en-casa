import math

class Punto:
    def __init__(self, coordenadaX = 0, coordenadaY = 0):
        if coordenadaX > 100 or coordenadaX < -100 or coordenadaY > 100 or coordenadaX < -100:
            raise ValueError("Las coordenadas deben de estar entre -100 y 100")
        self.coordenadaX = coordenadaX
        self.coordenadaY = coordenadaY

    def __eq__(self, punto : Punto):
        if punto.coordenadaY == self.coordenadaY and punto.coordenadaX == self.coordenadaX:
            return True
        else:
            return False

    def __str__(self):
        return f"Punto({self.coordenadaX},{self.coordenadaY})"

class Segmento:
    def __init__(self, puntoA:Punto=Punto(0,0), puntoB:Punto=Punto(1,1)):
        self.puntoA = puntoA
        self.puntoB = puntoB

    def __eq__(self, segmento: Segmento):
        if self.puntoA == segmento.puntoA and self.puntoB == segmento.puntoB:
            return True
        else:
            return False

    def longitud(self):
        distX = self.puntoB.coordenadaX - self.puntoA.coordenadaX
        distY = self.puntoB.coordenadaY - self.puntoA.coordenadaY
        return math.sqrt(distX**2 + distY**2)

    def __str__(self):
        return f"Segmento[{self.puntoA}, {self.puntoB}]"

punto1 = Punto(3,4)
punto2 = Punto(3,-3)
segmento1 = Segmento(punto1, punto2)
print(punto1)
print(punto2)
print(segmento1)
print("Longitud del segmento: ", segmento1.longitud())