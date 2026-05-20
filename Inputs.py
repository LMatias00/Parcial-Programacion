def verificar_cadena_entero(cadena: str) -> bool:
    """ Verifica si una cadena representa un numero entero positivo

    Args:
        cadena (str): Cadena de texto a verificar

    Returns:
        bool: True si es un numero entero valido, False si no lo es.
    """

    if len(cadena) > 0:
        bandera_entero = True
    else:
        bandera_entero = False

    for i in range(len(cadena)):
        caracter = cadena[i]
        caracter_ascii = ord(caracter)

        if caracter_ascii > 57 or caracter_ascii < 48:
            bandera_entero = False
            break
    return bandera_entero

def cargar_votos(vector: list, cantidad_elementos: int, clave: str) -> bool:
    """ Carga numeros enteros positivos en un array (vector).

    La función solicita al usuario el ingreso de numeros enteros positivos.
    La función no permite: letras, simbolos, numeros negativos, ceros

    Args:
        vector (list): lista donde se guardarán los numeros.
        cantidad_elementos (int): cantidad de numeros a ingresar.
        clave (str): Texto de mensaje de entrada.

    Returns:
        True -> Si la carga de numeros se realizó correctamente.
        False -> Si ocurrió un error en los párametros.
    """
    retorno = False
    if type(vector) == list and type(cantidad_elementos) == int and type(clave) == str:
        for i in range(cantidad_elementos):
            
            cadena = input(f"Ingrese el {i + 1}° {clave}: ")

            while verificar_cadena_entero(cadena) == False:
                print("Dato inválido. Debe ingresar un número entero.")
                cadena = input(f"Reingrese el {i + 1}° {clave}: ")

            numero = int(cadena)

            while numero <= 0:
                print("No se permiten numeros negativos ni ceros.")
                cadena = input(f"Reingrese el {i + 1}° {clave}: ")

                while verificar_cadena_entero(cadena) == False and verificar_cadena_entero(cadena[1:]) == False:                    
                    print("Dato inválido. Debe ingresar un número entero.")
                    cadena = input(f"Reingrese el {i + 1}° {clave}: ")
                numero = int(cadena)
            
            vector.append(numero)
            retorno = True
    return retorno