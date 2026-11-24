import math

def calcularValorBruto(num : float, iva : str) -> float:
    """
    Funcion para calcular el precio de un producto con su iva

    Args: 
        num(float): precio del producto sin iva
        iva(str): puede ser general, reducido o superreducido, tipo de iva.

    Return:
        float: devolvemos el precio con el iva incluido
    """

    tipoIva = iva.upper()

    if tipoIva not in ["GENERAL", "REDUCIDO", "SUPERREDUCIDO"]:
        raise ValueError("El tipo de iva es incorrecto")

    if tipoIva == "GENERAL":
        resultado=  num + (num * 0.21)
    elif tipoIva == "REDUCIDO":
        resultado = num + (num * 0.10)
    elif tipoIva == "SUPERREDUCIDO":    
        resultado= num + (num * 0.04)

    return math.ceil(resultado * 100) / 100

print(calcularValorBruto(11, "general"))
print(calcularValorBruto(9.7, "reducido"))
print(calcularValorBruto(14, "superreducido"))

