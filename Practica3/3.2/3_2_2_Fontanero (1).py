
import numpy as np


def ordenar_indices_asc(tiempos):
    """Devuelve los índices de las tareas ordenados de menor a mayor tiempo."""
    pendientes = []
    for i in range(len(tiempos)):
        pendientes.append(i)

    orden = []
    while len(pendientes) > 0:
        menor = pendientes[0]
        for i in pendientes:
            if tiempos[i] < tiempos[menor]:
                menor = i
        orden.append(menor)
        pendientes.remove(menor)
    return orden


def calcular_cota_optimista(tiempos, orden_asc, usado, acum, suma):
    """
    orden_asc: índices de las tareas de menor a mayor tiempo, usado: tareas ya atendidas,
    acum: instante actual, suma: suma de esperas ya acumulada.
    """
    for i in orden_asc:
        if not usado[i]:
            acum = acum + tiempos[i]
            suma = suma + acum
    return suma


def calcular_cota_pesimista(tiempos):
    """Voraz. Devuelve (suma de esperas, orden de atención)."""
    orden = ordenar_indices_asc(tiempos)
    acum = 0
    suma = 0
    for i in orden:
        acum = acum + tiempos[i]
        suma = suma + acum
    return suma, orden


def backtracking(tiempos, orden_asc, k, acum, suma, usado, sol, best, usar_cota=True):
    best["iters"] += 1
    n = len(tiempos)

    # Caso base: todas las tareas atendidas
    if k == n:
        if suma < best["cost"]:
            best["cost"] = suma
            best["solution"] = sol.copy()
        return

    # Poda por cota optimista
    if usar_cota:
        cota = calcular_cota_optimista(tiempos, orden_asc, usado, acum, suma)
        if cota >= best["cost"]:
            return

    for i in range(n):
        if not usado[i]:
            usado[i] = True
            sol.append(i)
            nuevo_acum = acum + tiempos[i]
            nueva_suma = suma + nuevo_acum
            backtracking(tiempos, orden_asc, k + 1, nuevo_acum, nueva_suma,
                         usado, sol, best, usar_cota)
            sol.pop()
            usado[i] = False


def fontanero_backtracking(tiempos, usar_cota=True, usar_voraz=True, mostrar_llamadas=False):
    """Devuelve (tiempo medio de espera, orden de las tareas)."""
    n = len(tiempos)
    if n == 0:
        return 0, []

    best = {"solution": None, "cost": np.inf, "iters": 0}

    if usar_voraz:
        coste, orden = calcular_cota_pesimista(tiempos)
        best["cost"] = coste
        best["solution"] = orden

    orden_asc = ordenar_indices_asc(tiempos)
    usado = [False] * n
    backtracking(tiempos, orden_asc, 0, 0, 0, usado, [], best, usar_cota)

    if mostrar_llamadas:
        print("Llamadas recursivas:", best["iters"])

    # best["cost"] es la suma de esperas; la media es la suma entre n
    return best["cost"] / n, best["solution"]


if __name__ == '__main__':
    print(fontanero_backtracking([5, 2, 8]))     # (8.0, [1, 0, 2])
    print(fontanero_backtracking([3, 3, 1]))     # (4.0, [2, 0, 1])

    tiempos = [7, 3, 9, 1, 5, 8, 2, 6]
    print("Básica:")
    fontanero_backtracking(tiempos, False, False, True)
    print("Con cota:")
    fontanero_backtracking(tiempos, True, False, True)
    print("Con cota y voraz:")
    fontanero_backtracking(tiempos, True, True, True)



"""
Práctica 3.2.2: Fontanero diligente (Vuelta atrás)

Codificación de la solución:
    Permutación de las tareas: lista de índices en el orden en que se atienden.
    El valor devuelto es el tiempo medio de espera E (internamente se minimiza la
    suma de esperas, que es equivalente). Sin tareas: (0, []). Siempre hay solución.

Decisión en cada nivel k:
    Qué tarea (de las no atendidas) se atiende en k-ésimo lugar.

Podas:
    - Factibilidad: no hace falta, cualquier permutación es válida.
    - Cota: si la cota optimista no mejora la mejor solución conocida, se corta la rama.

Cota optimista:
    A las esperas ya acumuladas se suman las de las tareas que faltan atendidas de
    menor a mayor tiempo, que es el mejor orden posible para ellas. Nunca supera
    el óptimo.

Cota pesimista (estrategia voraz):
    Atender primero la tarea más corta. Devuelve (suma de esperas, orden).
"""