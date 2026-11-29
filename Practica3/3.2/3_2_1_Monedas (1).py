
import math
import numpy as np


def ordenar_indices_desc(monedas):
    """Devuelve los índices de las monedas ordenados de mayor a menor valor."""
    pendientes = []
    for i in range(len(monedas)):
        pendientes.append(i)

    orden = []
    while len(pendientes) > 0:
        mejor = pendientes[0]
        for i in pendientes:
            if monedas[i] > monedas[mejor]:
                mejor = i
        orden.append(mejor)
        pendientes.remove(mejor)
    return orden


def calcular_cota_optimista(C, i, M, sol):
    """
    C: monedas (ordenadas), i: nivel actual, M: dinero que falta,
    sol: cantidades ya decididas de los tipos anteriores.
    """
    monedas_usadas = sum(sol)

    if M == 0:
        return monedas_usadas
    if i >= len(C):
        return np.inf          # falta dinero y no quedan tipos de moneda

    # la mayor moneda disponible de las que aún se pueden usar
    mayor = C[i]
    for k in range(i + 1, len(C)):
        if C[k] > mayor:
            mayor = C[k]

    return monedas_usadas + math.ceil(M / mayor)


def calcular_cota_pesimista(C, M): #voraz
    """Voraz. Devuelve (nº de monedas, cantidades alineadas con C) o (-1, None)."""
    cantidades = [0] * len(C)
    restante = M

    for j in ordenar_indices_desc(C):
        cantidades[j] = restante // C[j]
        restante = restante - cantidades[j] * C[j]

    if restante != 0:
        return -1, None        # el voraz no ha conseguido formar M
    return sum(cantidades), cantidades


def backtracking(C, M, i, sol, best, usar_cota=True):
    best["iters"] += 1

    # Caso base: ya se ha decidido la cantidad de todos los tipos
    if i == len(C):
        if M == 0 and sum(sol) < best["cost"]:
            best["cost"] = sum(sol)
            best["solution"] = sol.copy()      # copia, porque sol seguirá cambiando
        return

    # Poda por cota optimista
    if usar_cota:
        cota = calcular_cota_optimista(C, i, M, sol)
        if cota >= best["cost"]:
            return

    # Probamos de más a menos monedas del tipo i
    max_cantidad = M // C[i]
    for cantidad in range(max_cantidad, -1, -1):
        sol.append(cantidad)
        backtracking(C, M - cantidad * C[i], i + 1, sol, best, usar_cota)
        sol.pop()                              # deshacer la decisión


def monedas_backtracking(C, M, usar_cota=True, usar_voraz=True, mostrar_llamadas=False):
    """Devuelve (nº de monedas, vector de cantidades) o (-1, None)."""
    best = {"solution": None, "cost": np.inf, "iters": 0}

    # Trabajamos con las monedas ordenadas de mayor a menor
    orden = ordenar_indices_desc(C)
    C_ord = []
    for j in orden:
        C_ord.append(C[j])

    # Inicialización voraz (solo si el voraz encontró solución; si no, queda infinito)
    if usar_voraz:
        coste, sol = calcular_cota_pesimista(C_ord, M)
        if coste != -1:
            best["cost"] = coste
            best["solution"] = sol

    backtracking(C_ord, M, 0, [], best, usar_cota)

    if mostrar_llamadas:
        print("Llamadas recursivas:", best["iters"])

    if best["solution"] is None:
        return -1, None

    # Devolvemos las cantidades en el orden original de la entrada
    solucion = [0] * len(C)
    for pos in range(len(orden)):
        solucion[orden[pos]] = best["solution"][pos]
    return best["cost"], solucion


if __name__ == '__main__':
    print(monedas_backtracking([1, 3, 5], 13))   # (3, [0, 1, 2])
    print(monedas_backtracking([4, 3], 6))       # (2, [0, 2])  el voraz falla
    print(monedas_backtracking([1, 3, 4], 6))    # (2, [0, 2, 0])
    print(monedas_backtracking([2, 5], 3))       # (-1, None)

    print("Básica:")
    monedas_backtracking([1, 5, 10, 25, 50], 137, False, False, True)
    print("Con cota:")
    monedas_backtracking([1, 5, 10, 25, 50], 137, True, False, True)
    print("Con cota y voraz:")
    monedas_backtracking([1, 5, 10, 25, 50], 137, True, True, True)


"""
Práctica 3.2.1: Cambio de monedas (Vuelta atrás)

Codificación de la solución:
    Vector de longitud k donde solucion[j] es cuántas monedas se usan del tipo
    monedas[j] (en el mismo orden que la entrada). El valor es el nº total de
    monedas. Si no existe solución, devuelve (-1, None).

Decisión en cada nivel i:
    Cuántas monedas del i-ésimo tipo se usan (los tipos van de mayor a menor valor).

Podas:
    - Factibilidad: si ya no quedan tipos de moneda y aún falta dinero, la rama no vale.
    - Cota: si la cota optimista no mejora la mejor solución conocida, se corta la rama.

Cota optimista:
    Monedas usadas hasta ahora + mínimo de monedas para cubrir el dinero restante
    suponiendo que todas valieran como la moneda más grande que queda disponible.
    Nunca supera el óptimo, porque ninguna moneda real vale más que esa.

Cota pesimista (estrategia voraz):
    Ordenar las monedas de mayor a menor y coger todas las que quepan de cada tipo.
    Si no consigue formar M, devuelve (-1, None).

Versiones: básica (usar_cota=False, usar_voraz=False), con cota, y con voraz inicial.
"""