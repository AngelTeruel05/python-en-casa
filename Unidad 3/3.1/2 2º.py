import math

def convertirTemperatura(num : float, uni1 : str, uni2 : str) -> float :
    """
    Funcion para pasar de una unidad de temperatura a otra

    Args: 
        num(float): temperatura que queremos cambiar
        uni1(str): unidad de la temperatura que pasamos
        uni2(str): unidad a la que queremos pasar la temperatura
    Return:
        float: temperatura ya convertida
    """

    unidad1 = uni1.upper()
    unidad2 = uni2.upper()
    resultado = 0
    if unidad1 not in ["C", "F", "K"] or unidad2 not in ["C", "F", "K"]:
        raise ValueError("Las unidades de temperatura deben de ser: C, F o K")

    if unidad1 == "C":
        if unidad2 == "F":
            resultado = num + 273.15
        if unidad2 == "K":
            resultado = (num * 9/5) + 32
    if unidad1 == "F":
        if unidad2 == "C":
            resultado = (num - 32) * 5/9
        if unidad2 == "K":
            resultado = (num - 32) * 5/9 + 273.15
    if unidad1 == "K":
        if unidad2 == "C":
            resultado = num - 273.15
        if unidad2 == "F":
            resultado = (num - 273.15) * 9/5 + 32

    return math.ceil(resultado*100)/100

print(convertirTemperatura(273.15, "K", "C"))  # 0.0      
print(convertirTemperatura(373.15, "K", "C"))  # 100.0    
print(convertirTemperatura(273.15, "K", "F"))  # 32.0     
print(convertirTemperatura(300, "K", "F"))      # 80.33...