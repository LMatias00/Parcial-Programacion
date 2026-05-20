def sumar_votos(votos: list) -> int:
    """ Suma todos los votos de la lista

    Args:
        votos (list): Lista con la cantidad de votos de cada partido

    Returns:
        int: Suma total de todos los votos
    """
    acumulador = 0

    for i in range(len(votos)):
        acumulador += votos[i] 

    return acumulador

def sumar_votos_filtrados(votos: list, indices: list) -> int: 
    """ Suma los votos de los partidos filtrados

    Args:
        votos (list): Lista con la cantidad de votos de cada partido
        indices (list): Lista con los indices de los partidos filtrados

    Returns:
        int: Suma total de los votos de los partidos filtrados
    """
    acumulador = 0

    for i in range(len(indices)):
        pos = indices[i]
        acumulador += votos[pos]
    return acumulador

def calcular_promedio_filtrados(votos: list, indices: list) -> float:
    """ Calcula el promedio de votos de los partidos filtrados

    Args:
        votos (list): Lista con la cantidad de votos de cada partido
        indices (list): Lista con los indices de los partidos filtrados

    Returns:
        float: _description_
    """
    acumulador = sumar_votos_filtrados(votos, indices) 
    promedio = acumulador / len(indices)      
    return promedio

def calcular_porcentaje(votos: list) -> list:
    """Calcula el porcentaje de votos de cada partido.

    Args:
        votos (list): Lista con la cantidad de votos de cada partido

    Returns:
        list: Lista con el porcentaje de votos de cada partido
    """
    total = sumar_votos(votos)
    porcentajes = []

    for i in range(len(votos)):
        porcentaje = (votos[i] * 100) / total
        porcentajes.append(porcentaje)

    return porcentajes

def calcular_promedio_general(votos: list) -> float:
    suma = sumar_votos(votos)
    promedio = suma / len(votos)
    return promedio


# PUNTO 3
def calcular_porcentaje_menor_10(partidos: list, votos: list) -> list:
    """ Obtiene los indices de los partidos con menos del 10% de votos

    Args:
        partidos (list): Lista con los nombres de los partidos
        votos (list): Lista con la cantidad de votos de cada partido.

    Returns:
        list: Lista con los indices de los partidos con menos del 10%
    """
    porcentajes = calcular_porcentaje(votos) 
    porcentaje_menor = []

    for i in range(len(partidos)):
        if porcentajes[i] < 10:
            porcentaje_menor.append(i)

    return porcentaje_menor

def calcular_porcentaje_menor_15(partidos: list, votos: list) -> list:
    """ Obtiene los indices de los partidos con menos del 15% de votos

    Args:
        partidos (list): Lista con los nombres de los partidos
        votos (list): Lista con la cantidad de votos de cada partido.

    Returns:
        list: Lista con los indices de los partidos con menos del 15%
    """
    porcentajes = calcular_porcentaje(votos)  
    porcentaje_menor = []

    for i in range(len(partidos)):
        if porcentajes[i] < 15:
            porcentaje_menor.append(i)

    return porcentaje_menor

def calcular_porcentaje_menor_20(partidos: list, votos: list) -> list:
    """ Obtiene los indices de los partidos con menos del 20% de votos

    Args:
        partidos (list): Lista con los nombres de los partidos
        votos (list): Lista con la cantidad de votos de cada partido.

    Returns:
        list: Lista con los indices de los partidos con menos del 20%
    """
    porcentajes = calcular_porcentaje(votos)  
    porcentaje_menor = []

    for i in range(len(partidos)):
        if porcentajes[i] < 20:
            porcentaje_menor.append(i)

    return porcentaje_menor

def calcular_porcentaje_acumulado(votos: list, indices: list) -> float:
    """ Calcula el porcentaje acumulado de votos para un conjunto de partidos.

    Args:
        votos (list): Lista con la cantidad de votos de cada partido.
        indices (list): Lista con los índices de los partidos a considerar.

    Returns:
        float: Porcentaje acumulado de votos de los partidos indicados
        respecto al total de votos.
    """
    total = sumar_votos(votos)
    porcentaje_acumulado = 0

    for i in range(len(indices)):
        pos = indices[i]
        porcentaje = (votos[pos] * 100) / total
        porcentaje_acumulado += porcentaje

    return porcentaje_acumulado

def calcular_partido_mas_500_votos(partidos: list, votos: list) -> list:
    """ Obtiene los índices de los partidos que superan los 500 votos.

    Args:
        partidos (list): Lista con los nombres de los partidos.
        votos (list): Lista con la cantidad de votos de cada partido.

    Returns:
        list: Lista con los índices de los partidos que tienen más de 500 votos.
    """
    indices = [] 

    for i in range(len(partidos)): 
        if votos[i] > 500: 
            indices.append(i)
    return indices

def calcular_partido_mas_1000_votos(partidos: list, votos: list) -> list:
    """Obtiene los índices de los partidos que superan los 1000 votos.

    Args:
        partidos (list): Lista con los nombres de los partidos.
        votos (list): Lista con la cantidad de votos de cada partido.

    Returns:
        list: Lista con los índices de los partidos que tienen más de 500 votos.
    """
    indices = []

    for i in range(len(partidos)): 
        if votos[i] > 1000: 
            indices.append(i)
    return indices

def calcular_partido_sobre_promedio(partidos: list, votos: list) -> list:
    """ Obtiene los índices de los partidos que superan el promedio general de votos.

    Args:
        partidos (list): Lista con los nombres de los partidos.
        votos (list): Lista con la cantidad de votos de cada partido.

    Returns:
        list: Lista con los índices de los partidos que superan el promedio general.
    """

    promedio = calcular_promedio_general(votos) 

    indices = [] 

    for i in range(len(partidos)):
        if votos[i] > promedio: 
            indices.append(i) 
    return indices

def calcular_partido_menos_votado(partidos:list, votos: list) -> list:
    """ Obtiene el índice del partido que tiene menor cantidad de votos.

    Args:
        partidos (list): Lista con los nombres de los partidos.
        votos (list): Lista con la cantidad de votos de cada partido.

    Returns:
        int: Indice del partido menos votado.
    """

    minimo = votos[0]
    indice_minimo = 0

    for i in range(len(partidos)):
        if votos[i] < minimo: 
            minimo = votos[i]
            indice_minimo = i
    return indice_minimo

def calcular_segunda_vuelta(partidos:list, votos: list) -> int:
    """ Determina si algún partido ganó en primera vuelta con más del 50% de los votos.

    Args:
        partidos (list): Lista con los nombres de los partidos.
        votos (list): Lista con la cantidad de votos de cada partido.

    Returns:
        int: Indice del partido ganador si superó el 50%, o -1 si ningún partido
        superó ese porcentaje y se debe ir a segunda vuelta.
    """
    porcentajes = calcular_porcentaje(votos)
    indice_ganador = -1

    for i in range(len(partidos)):
        if porcentajes[i] > 50:
            indice_ganador = i 
    return indice_ganador


def cargar_datos_hardcodeados(votos: list, partidos: list) -> None:
    """Carga datos fijos de partidos y votos en las listas recibidas.

    Args:
        votos (list): Lista donde se cargarán los votos de cada partido.
        partidos (list): Lista donde se cargarán los nombres de los partidos.

    Returns:
        None: No retorna nada, simplemente modifica las listas recibidas.
    """
    votos_partidos = [888, 555, 333, 1850, 999, 777, 1400, 180, 2500, 60]
    partidos_hardcodeados = ["Partido A", "Partido B", "Partido C", "Partido D", "Partido E", "Partido F", "Partido G", "Partido H", "Partido I", "Partido J"]
    
    votos[:] = votos_partidos.copy()
    partidos[:] = partidos_hardcodeados.copy()