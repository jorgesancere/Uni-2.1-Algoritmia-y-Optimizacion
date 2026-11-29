
import numpy as np

# abajo, derecha, arriba, izquierda
MOVIMIENTOS = ((1, 0), (0, 1), (-1, 0), (0, -1))


def distancias_a_meta(L):
    """dist[f][c] = movimientos mínimos de (f, c) a la meta (infinito si no se llega)."""
    n = len(L)
    m = len(L[0])
    dist = []
    for f in range(n):
        dist.append([np.inf] * m)

    dist[n - 1][m - 1] = 0
    cola = [(n - 1, m - 1)]
    pos = 0
    while pos < len(cola):
        f, c = cola[pos]
        pos = pos + 1
        for df, dc in MOVIMIENTOS:
            nf = f + df
            nc = c + dc
            if 0 <= nf < n and 0 <= nc < m:
                if L[nf][nc] == 1 and dist[nf][nc] == np.inf:
                    dist[nf][nc] = dist[f][c] + 1
                    cola.append((nf, nc))
    return dist


def ordenar_vecinos(vecinos, dist):
    """Ordena las casillas vecinas de la más cercana a la meta a la más lejana."""
    pendientes = vecinos.copy()
    ordenados = []
    while len(pendientes) > 0:
        mejor = pendientes[0]
        for v in pendientes:
            if dist[v[0]][v[1]] < dist[mejor[0]][mejor[1]]:
                mejor = v
        ordenados.append(mejor)
        pendientes.remove(mejor)
    return ordenados


def calcular_cota_optimista(dist, f, c, pasos):
    """Movimientos ya hechos + distancia real que falta hasta la meta."""
    return pasos + dist[f][c]


def calcular_cota_pesimista(L):
    """Voraz. Devuelve (movimientos, camino) o (-1, None) si se atasca."""
    n = len(L)
    m = len(L[0])
    meta = (n - 1, m - 1)

    visitada = []
    for f in range(n):
        visitada.append([False] * m)
    visitada[0][0] = True

    actual = (0, 0)
    camino = [actual]

    while actual != meta:
        mejor = None
        mejor_d = None
        for df, dc in MOVIMIENTOS:
            nf = actual[0] + df
            nc = actual[1] + dc
            if 0 <= nf < n and 0 <= nc < m:
                if L[nf][nc] == 1 and not visitada[nf][nc]:
                    d = abs(meta[0] - nf) + abs(meta[1] - nc)
                    if mejor is None or d < mejor_d:
                        mejor = (nf, nc)
                        mejor_d = d
        if mejor is None:
            return -1, None                    # callejón sin salida
        visitada[mejor[0]][mejor[1]] = True
        camino.append(mejor)
        actual = mejor

    return len(camino) - 1, camino


def backtracking(L, dist, f, c, pasos, visitada, camino, best, usar_cota=True):
    best["iters"] += 1
    n = len(L)
    m = len(L[0])

    # Caso base: hemos llegado a la meta
    if f == n - 1 and c == m - 1:
        if pasos < best["cost"]:
            best["cost"] = pasos
            best["solution"] = camino.copy()
        return

    # Poda por cota optimista (si la meta es inalcanzable, la cota es infinito)
    if usar_cota:
        cota = calcular_cota_optimista(dist, f, c, pasos)
        if cota >= best["cost"]:
            return

    # Casillas a las que nos podemos mover
    vecinos = []
    for df, dc in MOVIMIENTOS:
        nf = f + df
        nc = c + dc
        if 0 <= nf < n and 0 <= nc < m:
            if L[nf][nc] == 1 and not visitada[nf][nc]:
                vecinos.append((nf, nc))

    if usar_cota:
        vecinos = ordenar_vecinos(vecinos, dist)   # primero las más cercanas a la meta

    for nf, nc in vecinos:
        visitada[nf][nc] = True
        camino.append((nf, nc))
        backtracking(L, dist, nf, nc, pasos + 1, visitada, camino, best, usar_cota)
        camino.pop()                               # deshacer
        visitada[nf][nc] = False


def laberinto_backtracking(L, usar_cota=True, usar_voraz=True, mostrar_llamadas=False):
    """Devuelve (nº de movimientos, camino) o (-1, None)."""
    n = len(L)
    m = len(L[0])

    if L[0][0] == 0 or L[n - 1][m - 1] == 0:
        return -1, None

    best = {"solution": None, "cost": np.inf, "iters": 0}

    if usar_voraz:
        coste, camino = calcular_cota_pesimista(L)
        if coste != -1:
            best["cost"] = coste
            best["solution"] = camino

    dist = None
    if usar_cota:
        dist = distancias_a_meta(L)

    visitada = []
    for f in range(n):
        visitada.append([False] * m)
    visitada[0][0] = True

    backtracking(L, dist, 0, 0, 0, visitada, [(0, 0)], best, usar_cota)

    if mostrar_llamadas:
        print("Llamadas recursivas:", best["iters"])

    if best["solution"] is None:
        return -1, None
    return best["cost"], best["solution"]


if __name__ == '__main__':
    print(laberinto_backtracking([[1, 1, 1], [1, 0, 1], [0, 0, 1]]))   # 4 movimientos
    print(laberinto_backtracking([[0, 1], [1, 1]]))                    # (-1, None)

    L = [[1, 1, 1, 1, 1],
         [1, 0, 1, 0, 1],
         [1, 1, 1, 0, 1],
         [0, 1, 0, 1, 1],
         [1, 1, 1, 1, 1]]
    print("Básica:")
    laberinto_backtracking(L, False, False, True)
    print("Con cota:")
    laberinto_backtracking(L, True, False, True)
    print("Con cota y voraz:")
    laberinto_backtracking(L, True, True, True)



"""
Práctica 3.2.4: Laberinto con cuatro movimientos (Vuelta atrás)

Codificación de la solución:
    Lista de casillas (fila, columna) desde (0, 0) hasta (n-1, m-1).
    El valor es el nº de movimientos (casillas - 1).
    Si no hay camino (o inicio/meta son inaccesibles): (-1, None).

Decisión en cada paso:
    A qué casilla vecina (accesible y no visitada) moverse.

Podas:
    - Factibilidad: si la meta es inalcanzable desde la casilla actual (distancia infinita).
    - Cota: movimientos hechos + cota optimista >= mejor camino conocido.

Cota optimista:
    Distancia REAL a la meta calculada con un recorrido en anchura (BFS) desde la meta
    sin tener en cuenta las casillas visitadas. Permitir repetir casillas solo puede
    acortar el camino, así que nunca supera el óptimo. Es mucho más ajustada que
    la distancia Manhattan.

Cota pesimista (estrategia voraz):
    Desde la casilla actual, ir a la vecina accesible no visitada más cercana a la
    meta (distancia Manhattan), sin volver atrás. Si se atasca devuelve (-1, None).
"""