"""Clasifica sesiones de clientes según su duración y número de clics.

Ejercicio académico basado en el Problema 1 del Banco de Problemas
Fase 5 - Evaluación Final POA, curso Fundamentos de Programación (UNAD).
Los registros incluidos son datos de ejemplo creados para demostrar la lógica.
"""

# Cada fila contiene: [ID del cliente, duración en segundos, número de clics].
sesiones = [
    [1001, 181, 9],  # Alto: supera ambos umbrales altos.
    [1002, 180, 9],  # Medio: 180 no es mayor que 180.
    [1003, 181, 8],  # Medio: 8 no es mayor que 8.
    [1004, 59, 9],   # Bajo: duración menor que 60.
    [1005, 181, 2],  # Bajo: menos de 3 clics.
    [1006, 60, 3],   # Medio: las igualdades no activan la regla de Bajo.
]


def clasificar_compromiso(duracion, clics):
    """Devuelve Alto, Bajo o Medio usando los umbrales del enunciado."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(datos_sesiones):
    """Recorre las sesiones y presenta el ID con su clasificación."""
    print("INFORME DE COMPROMISO DE SESIONES")
    print("ID del cliente | Clasificación")
    print("---------------|--------------")

    for sesion in datos_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<14} | {clasificacion}")


if __name__ == "__main__":
    mostrar_informe(sesiones)
