def convertirTemperatura(temperatura : float, uni1 : str, uni2:str ) -> float:
    """
    Funcion para cambiar la unidad de temperatura
    Args:
        temperatura(float): temperatura
        uni1(str): unidad en la que viene la temperatura
        uni2(str): unidad a la que queremos cambiar la temperatura

    Return:
        float: temperatura convertida a la unidad2
    """
    unidad1 = uni1.upper()
    unidad2 = uni2.upper()

    if unidad1 not in ["C", "K", "F"] or unidad2 not in ["C", "K", "F"]:
        raise ValueError("Las unidades posibles solo pueden ser C, K o F")

    if unidad1 == "C" and unidad2 == "K":
        return temperatura + 273.15
    if unidad1 == "C" and unidad2 == "F":
        return (temperatura * 9/5) + 32
    if unidad1 == "K" and unidad2 == "C":
        return temperatura - 273.15
    if unidad1 == "K" and unidad2 == "F":
        return (temperatura - 273.15) * 9/5 + 32
    if unidad1 == "F" and unidad2 == "C":
        return (temperatura - 32) * 5/9
    if unidad1 == "F" and unidad2 == "K":
        return (temperatura - 32) * 5/9 + 273.15
    
print(convertirTemperatura(273.15, "K", "C"))  # 0.0
print(convertirTemperatura(373.15, "K", "C"))  # 100.0
print(convertirTemperatura(273.15, "K", "F"))  # 32.0
print(convertirTemperatura(300, "K", "F"))      # 80.33...