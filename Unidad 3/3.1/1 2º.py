def comprobarLetraDNI(dni : str) -> bool:
    """
    Comprueba si un dni es valido o no

    Args:
        dni (string): dni que pasamos para saber si es valido
    Return: 
        bool: true si es correcto false si no es valido
    """

    if len(dni) != 9:
        return False
    
    letras = "TRWAGMYFPDXBNJZSQVHLCKE"

    letra = dni[-1].upper()

    numeros = int (dni[:-1])

    resto = numeros % 23

    if letras[resto] == letra:
        return True
    else:
        return False

print(comprobarLetraDNI("77797584S"))
print(comprobarLetraDNI("777975842S"))
print(comprobarLetraDNI("77797584M"))





