from Inputs import *
from Prints import *

def menu():
    partidos = ["Partido A", "Partido B", "Partido C", "Partido D", "Partido E"]
    votos = []

    opcion = ""

    while opcion != "13":
        print(" ---------- MENU DE OPCIONES ----------")
        print("1) Cargar votos.")
        print("2) Mostrar votos.")
        print("3) Partidos con menos del 10% votos.")
        print("4) Partidos con menos del 15% votos.")
        print("5) Partidos con menos del 20% votos.")
        print("6) Partidos con más de 500 votos.")
        print("7) Partidos con más de 1000 votos.")
        print("8) Partidos por encima del promedio.")
        print("9) Partido menos votado.")
        print("10) Verificar segunda vuelta.")
        print("11) Hardcodear vector.")
        print("13) Salir del programa.")

        opcion = input("Ingresa una opcion: ")

        match opcion:

            case "1":
                if len(votos) == 0: # Si la cadena esta vacia
                    cargar_votos(votos, 5, "voto del partido politico")
                else:
                    print("Los votos ya fueron cargados.")

            case "2":
                if len(votos) > 0:
                    mostrar_votos(partidos, votos)
                else:
                    print("Primero debe cargar los votos.")
    
            case "3":
                if len(votos) > 0:
                    indices = calcular_porcentaje_menor_10(partidos, votos)
                    mostrar_menor_10(partidos, votos, indices)
                else:
                    print("Primero debe cargar los votos.")
            case "4":
                if len(votos) > 0:
                    indices = calcular_porcentaje_menor_15(partidos, votos)
                    mostrar_menor_15(partidos, votos, indices)
                else:
                    print("Primero debe cargar los votos.")
            case "5":
                if len(votos) > 0:
                    indices = calcular_porcentaje_menor_20(partidos, votos)
                    mostrar_menor_20(partidos, votos, indices)
                else:
                    print("Primero debe cargar los votos.")
            case "6":
                if len(votos) > 0:
                    indices = calcular_partido_mas_500_votos(partidos, votos)
                    mostrar_votos_500(partidos, votos, indices)
                else:
                    print("Primero debe cargar los votos.")
            case "7":
                if len(votos) > 0:
                    indices = calcular_partido_mas_1000_votos(partidos, votos)
                    mostrar_votos_1000(partidos, votos, indices)
                else:
                    print("Primero debe cargar los votos")
            case "8":
                if len(votos) > 0:
                    indices = calcular_partido_sobre_promedio(partidos, votos)
                    mostrar_partido_sobre_promedio(partidos, votos, indices) 
                else:
                    print("Primero debe cargar los votos.")
            case "9":
                if len(votos) > 0:
                    mostrar_partido_menos_votado(partidos, votos)
                else:
                    print("Primero debe cargar los votos.")
            case "10":
                if len(votos) > 0:
                    mostrar_segunda_vuelta(partidos, votos)
                else:
                    print("Primero debe cargar los votos.")
            case "11":
                cargar_datos_hardcodeados(votos, partidos)
                print("Vector hardcodeado correctamente. Vuelva a la opción 2")
            case "13":
                print("Saliendo...")
            case _:
                print("Opción inválida.")
        if opcion != "13":
            input("\nPresione Enter para continuar...")