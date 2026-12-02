import math
class Punto:

    def __init__(self, x=0, y=0):
        if x > 100 or x < -100 or y > 100 or y < -100:
            raise ValueError("Las coordenadas deben estar entre -100 y 100")
        self.x = x
        self.y = y
    def __eq__(self, punto:Punto):
        if(punto.x == self.x and punto.y == self.y):
            return True
        else:
            return False

    def __str__(self):
        return f"(X:{self.x}, Y:{self.y})"
    
class Segmento:
    def __init__(self, puntoA:Punto=Punto(0,0), puntoB:Punto=puntoA(1,1)):
        self.puntoA = puntoA
        self.puntoB = puntoB

    def longitud(self):
        distX = self.puntoB.x - self.puntoA.x
        distY = self.puntoB.y - self.puntoA.y
        return math.sqrt(distX**2 + distY**2)   

    def __eq__(self, segmento: Segmento):
        if self.puntoA == segmento.puntoA and self.puntoB == segmento.puntoB:
            return True
        else:
            return False
    def __str__(self):
        return f"Segmento[{self.puntoA}, {self.puntoB}]"  

punto1 = Punto(3,4)                                                 
punto2 = Punto(3,-3)                                  
segmento1 = Segmento(punto1, punto2)                  
print(punto1)                                         
print(punto2)                                         
print(segmento1)                                      
print("Longitud del segmento: ", segmento1.longitud())