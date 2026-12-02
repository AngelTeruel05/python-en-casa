class Jarra:
    def __init__(self,capacidad, cantidad = 0):

        if capacidad <= 0:
            raise ValueError("La capacidad de la jarra debe ser mayor que cero")
        if cantidad < 0:
            raise ValueError("La cantidad inicial debe estar entre 0 y la capacidad de la jarra")
        if cantidad > capacidad:
            print("La cantidad sobrepasa la capacidad asi que se llenara hasta donde se pueda")
            self.capacidad = capacidad
            self.cantidad = capacidad
        else:
            self.capacidad = capacidad
            self.cantidad = cantidad

    def llenar(self):
        self.cantidad = self.capacidad

    def vaciar(self):
        self.cantidad = 0

    def servir(self, cantidad):
        if cantidad > self.cantidad:
            raise ValueError("La cantidad a servir es mayor que la cantidad disponible en la jarra")
        self.cantidad -= cantidad

    def llenar_desde(self, jarra : Jarra):
        if jarra.cantidad <= (self.capacidad - self.cantidad):
            self.cantidad += jarra.cantidad
            jarra.vaciar()
        elif jarra.cantidad > (self.capacidad - self.cantidad):
            jarra.cantidad -= (self.capacidad - self.cantidad)
            self.llenar()

    def __str__(self):
        return f"Capacidad: {self.capacidad} | Cantidad: {self.cantidad}"

jarra1 = Jarra(500)        
jarra2 = Jarra(1000)               
jarra1.llenar()            
jarra2.llenar()            
jarra2.vaciar()            
jarra1.servir(200)         
jarra2.llenar_desde(jarra1)
print(jarra1)              
print(jarra2)              