from Funciones import *

def mostrar_votos(partidos: list, votos: list) -> None:
    total = sumar_votos(votos) #5000
    porcentajes = calcular_porcentaje(votos)

    print(f"\nEn esta elección se presentaron: {len(partidos)} partidos políticos.")
    print(f"Votaron en esta elección: {total} alumnos.\n")

    for i in range(len(partidos)):
        print(partidos[i])
        print(f"Cantidad de votos: {votos[i]}")
        print(f"Porcentaje de los votos: {porcentajes[i]:.2f}%")
        print("")
#---------------------------------------------------------------------
def mostrar_menor_10(partidos: list, votos: list, indices: list, mensaje_error: str = "No se encontraron partidos con menos del 10% votos") -> None:

    if len(indices) == 0:
        print(mensaje_error)
        return False

    porcentaje_acumulado = calcular_porcentaje_acumulado(votos, indices)
    porcentajes = calcular_porcentaje(votos)
    print("BUSQUEDA EXITOSA\n")

    for i in range(len(indices)):
        pos = indices[i]
        print(partidos[pos])
        print(f"Cantidad de votos: {votos[pos]}")
        print(f"Porcentaje de los votos: {porcentajes[pos]:.2f}%")
        print("")

    print(f"Porcentaje acumulado: {porcentaje_acumulado:.2f}%")
    return True
#---------------------------------------------------------------------
def mostrar_menor_15(partidos: list, votos: list, indices: list, mensaje_error: str = "No se encontraron partidos con menos del 15% votos") -> None:

    if len(indices) == 0:
        print(mensaje_error)
        return False

    porcentaje_acumulado = calcular_porcentaje_acumulado(votos, indices)
    porcentajes = calcular_porcentaje(votos) 

    print("BUSQUEDA EXITOSA\n")

    for i in range(len(indices)):
        pos = indices[i]
        print(partidos[pos])
        print(f"Cantidad de votos: {votos[pos]}")
        print(f"Porcentaje de los votos: {porcentajes[pos]:.2f}%")
        print("")

    print(f"Porcentaje acumulado: {porcentaje_acumulado:.2f}%")
    return True
#---------------------------------------------------------------------
def mostrar_menor_20(partidos: list, votos: list, indices: list, mensaje_error: str = "No se encontraron partidos con menos del 20% votos") -> None:

    if len(indices) == 0:
        print(mensaje_error)
        return False

    porcentaje_acumulado = calcular_porcentaje_acumulado(votos, indices)
    porcentajes = calcular_porcentaje(votos)  

    print("BUSQUEDA EXITOSA\n")

    for i in range(len(indices)):
        pos = indices[i]
        print(partidos[pos])
        print(f"Cantidad de votos: {votos[pos]}")
        print(f"Porcentaje de los votos: {porcentajes[pos]:.2f}%")
        print("")

    print(f"Porcentaje acumulado: {porcentaje_acumulado:.2f}%")
    return True
#---------------------------------------------------------------------
def mostrar_votos_500(partidos: list, votos: list, indices: list, mensaje_error: str = "No se encontraron votos mayores a 500") -> None:
    if len(indices) == 0:
        print(mensaje_error)
        return False

    suma_votos = sumar_votos_filtrados(votos, indices)
    porcentajes = calcular_porcentaje(votos)
    promedio = calcular_promedio_filtrados(votos, indices) 

    for i in range(len(indices)):
        pos = indices[i]
        print(partidos[pos]) 


        print(f"Cantidad de votos: {votos[pos]}")
        print(f"Porcentaje de los votos: {porcentajes[pos]:.2f}%")
        print("")

    print(f"(1) - La suma de votos de esta busqueda es de: {suma_votos}")
    print(f"(2) - La cantidad de partidos de esta busqueda es de: {len(indices)}")
    print(f"(3) - El promedio de votos de esta busqueda es de: {promedio:.2f}")
    return True

def mostrar_votos_1000(partidos: list, votos: list, indices: list, mensaje_error: str = "No se encontraron votos mayores a 1000") -> None:
    if len(indices) == 0:
        print(mensaje_error)
        return False

    suma_votos = sumar_votos_filtrados(votos, indices)
    porcentajes = calcular_porcentaje(votos)
    promedio = calcular_promedio_filtrados(votos, indices)

    for i in range(len(indices)):
        pos = indices[i] 
        print(partidos[pos]) 


        print(f"Cantidad de votos: {votos[pos]}")
        print(f"Porcentaje de los votos: {porcentajes[pos]:.2f}%")
        print("")

    print(f"(1) - La suma de votos de esta busqueda es de: {suma_votos}")
    print(f"(2) - La cantidad de partidos de esta busqueda es de: {len(indices)}")
    print(f"(3) - El promedio de votos de esta busqueda es de: {promedio:.2f}")
    return True

def mostrar_partido_sobre_promedio(partidos: list, votos: list, indices: list, mensaje_error: str = "No se encontraron partidos por encima del promedio") -> None:
    if len(indices) == 0:
        print(mensaje_error)
        return False
    
    promedio_general = calcular_promedio_general(votos)
    porcentaje_acumulado = calcular_porcentaje_acumulado(votos, indices)
    porcentaje = calcular_porcentaje(votos)

    print("")
    print(f"Promedio general de votos: {promedio_general:.2f}%")
    print(f"PARTIDOS QUE SUPERAN ESE PROMEDIO:\n")

    for i in range(len(indices)):
        pos = indices[i]
        print(partidos[pos])
        print(f"Cantidad de votos: {votos[pos]}")
        print(f"Porcentaje de los votos: {porcentaje[pos]:.2f}%")
        print("")
    
    print(f"Porcentaje acumulado: {porcentaje_acumulado:.2f}%")
    print("")
    return True

def mostrar_partido_menos_votado(partidos: list, votos: list) -> None:

    indice_minimo = calcular_partido_menos_votado(partidos, votos)
    porcentajes = calcular_porcentaje(votos)

    pos = indice_minimo

    print("")
    print("PARTIDOS CON MENOR CANTIDAD DE VOTOS:")
    print(partidos[pos])
    print(f"Cantidad de votos: {votos[pos]} votos")
    print(f"Porcentaje de los votos: {porcentajes[pos]:.2f}%")
    print("")

def mostrar_segunda_vuelta(partidos: list, votos: list) -> None:

    indice_ganador = calcular_segunda_vuelta(partidos, votos)
    porcentajes = calcular_porcentaje(votos)
    pos = indice_ganador

    print("")

    if indice_ganador == -1:
        print("Debe realizarse una segunda vuelta.")
    else:
        print("No debe realizarse una segunda vuelta electoral")
        print("PARTIDO GANADOR:")
        print(partidos[pos]) 
        print(f"Cantidad de votos: {votos[pos]}") 
        print(f"Porcentaje de los votos: {porcentajes[pos]:.2f}%") 