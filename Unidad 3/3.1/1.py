def comprobarDNI(dni : str) -> bool:
    """
    Comprueba si es un dni es valido o no

    Args:
        dni (str): El dni que queremos comprobar

    Returns:
        (bool): Si el dni es valido o no
    """
    valido = True
    if len(dni) != 9:
        valido = False
    
    letra = dni[-1].upper()
    numeroDNI = int (dni[:-1])

    resto = numeroDNI % 23
    letras = "TRWAGMYFPDXBNJZSQVHLCKE"

    if letras[resto] != letra:
        valido = False
    return valido
    
print(comprobarDNI("77797584S"))
print(comprobarDNI("77797584M"))
print(comprobarDNI("777975874S"))


    