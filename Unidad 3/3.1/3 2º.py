import math

def calcularValorBruto(precio : float, iva : str) -> float:
    """
    Funcion para calcular el precio de un producto con su iva              
    Args:                                                                 
        num(float): precio del producto sin iva                            
        iva(str): puede ser general, reducido o superreducido, tipo de iva.

    Return: 
        float: devolvemos el precio con el iva incluido
    """

    ivaUpper = iva.upper()

    if ivaUpper not in ["GENERAL", "REDUCIDO", "SUPERREDUCIDO"]:
        raise ValueError("El iva es invalido")

    resultado = 0

    if ivaUpper == "GENERAL":
        resultado = precio + (precio *0.21)
    if ivaUpper == "REDUCIDO":
        resultado = precio + (precio *0.10)
    if ivaUpper == "SUPERREDUCIDO":
        resultado = precio + (precio *0.04)

    return math.ceil(resultado * 100) / 100

print(calcularValorBruto(11, "general"))      
print(calcularValorBruto(9.7, "reducido"))    
print(calcularValorBruto(14, "superreducido"))