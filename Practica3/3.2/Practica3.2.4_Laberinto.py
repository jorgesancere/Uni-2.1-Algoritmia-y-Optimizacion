"""
Práctica 3.2.4: El laberinto con cuatro movimientos (Vuelta atrás)

Codificación de la solución:
    Secuencia de coordenadas [(0, 0), ..., (n-1, m-1)] del camino más corto.
    Si no existe camino válido, devuelve (-1, None).

Estrategia voraz (cota pesimista):
    Avanzar en cada paso hacia la casilla vecina accesible y no visitada cuya
    distancia Manhattan a la meta sea menor.

Cota optimista:
    Pasos dados hasta la casilla actual + distancia mínima real hasta la meta
    (calculada en anchura desde (n-1, m-1) sin restricción de casillas ya visitadas).
"""

INFINITO = float("inf")
MOVIMIENTOS = [(1, 0), (0, 1), (-1, 0), (0, -1)]

mejor_valor = INFINITO
mejor_solucion = None
llamadas = 0


def mejora(valor, mejor, sol):
    """Comprueba si un valor (real o cota) mejora al mejor conocido."""
    if valor == INFINITO:
        return False
    if valor < mejor:
        return True
    if valor == mejor and sol is None:
        return True
    return False


def calcular_distancias_meta(L):
    """Calcula la distancia mínima desde cada casilla hasta (n-1, m-1)."""
    n = len(L)
    m = len(L[0])
    distancias = []
    for _ in range(n):
        distancias.append([INFINITO] * m)

    distancias[n - 1][m - 1] = 0
    cola = [(n - 1, m - 1)]
    indice = 0

    while indice < len(cola):
        fila, col = cola[indice]
        indice += 1
        for df, dc in MOVIMIENTOS:
            nf = fila + df
            nc = col + dc
            if 0 <= nf < n and 0 <= nc < m:
                if L[nf][nc] == 1 and distancias[nf][nc] == INFINITO:
                    distancias[nf][nc] = distancias[fila][col] + 1
                    cola.append((nf, nc))

    return distancias


def cota_pesimista_laberinto(L):
    """Voraz: avanza siempre al vecino libre más cercano a la meta (Manhattan)."""
    n = len(L)
    m = len(L[0])
    meta_f = n - 1
    meta_c = m - 1

    visitada = []
    for _ in range(n):
        visitada.append([False] * m)
    visitada[0][0] = True

    fila = 0
    col = 0
    pasos = 0

    while (fila, col) != (meta_f, meta_c):
        mejor_vecino = None
        mejor_dist = INFINITO
        for df, dc in MOVIMIENTOS:
            nf = fila + df
            nc = col + dc
            if 0 <= nf < n and 0 <= nc < m:
                if L[nf][nc] == 1 and not visitada[nf][nc]:
                    dist = abs(meta_f - nf) + abs(meta_c - nc)
                    if dist < mejor_dist:
                        mejor_dist = dist
                        mejor_vecino = (nf, nc)
        if mejor_vecino is None:
            return INFINITO
        fila, col = mejor_vecino
        visitada[fila][col] = True
        pasos += 1

    return pasos


def cota_optimista_laberinto(distancias, fila, col, pasos):
    """Pasos actuales más la distancia mínima real desde (fila, col) a la meta."""
    if distancias[fila][col] == INFINITO:
        return INFINITO
    return pasos + distancias[fila][col]


def ordenar_vecinos(vecinos, distancias):
    """Ordena los vecinos de menor a mayor distancia a la meta."""
    pendientes = vecinos.copy()
    ordenados = []
    while pendientes:
        mejor = pendientes[0]
        for casilla in pendientes:
            if distancias[casilla[0]][casilla[1]] < distancias[mejor[0]][mejor[1]]:
                mejor = casilla
        ordenados.append(mejor)
        pendientes.remove(mejor)
    return ordenados


def bt_laberinto(L, distancias, fila, col, pasos, visitada, camino, usar_cota):
    global mejor_valor, mejor_solucion, llamadas
    llamadas += 1
    n = len(L)
    m = len(L[0])

    if fila == n - 1 and col == m - 1:
        if mejora(pasos, mejor_valor, mejor_solucion):
            mejor_valor = pasos
            mejor_solucion = camino.copy()
        return

    if usar_cota:
        estimacion = cota_optimista_laberinto(distancias, fila, col, pasos)
        if not mejora(estimacion, mejor_valor, mejor_solucion):
            return

    vecinos = []
    for df, dc in MOVIMIENTOS:
        nf = fila + df
        nc = col + dc
        if 0 <= nf < n and 0 <= nc < m:
            if L[nf][nc] == 1 and not visitada[nf][nc]:
                vecinos.append((nf, nc))

    if usar_cota:
        vecinos = ordenar_vecinos(vecinos, distancias)

    for nf, nc in vecinos:
        visitada[nf][nc] = True
        camino.append((nf, nc))
        bt_laberinto(L, distancias, nf, nc, pasos + 1, visitada, camino, usar_cota)
        camino.pop()
        visitada[nf][nc] = False


def laberinto_bt(L, usar_cota=True, usar_voraz=True):
    """Devuelve (num_movimientos, lista_casillas) o (-1, None) si no hay camino."""
    global mejor_valor, mejor_solucion, llamadas
    n = len(L)
    if n == 0 or len(L[0]) == 0:
        return -1, None
    m = len(L[0])

    mejor_solucion = None
    llamadas = 0

    if L[0][0] == 0 or L[n - 1][m - 1] == 0:
        return -1, None

    if usar_voraz:
        mejor_valor = cota_pesimista_laberinto(L)
    else:
        mejor_valor = INFINITO

    distancias = None
    if usar_cota:
        distancias = calcular_distancias_meta(L)

    visitada = []
    for _ in range(n):
        visitada.append([False] * m)
    visitada[0][0] = True

    bt_laberinto(L, distancias, 0, 0, 0, visitada, [(0, 0)], usar_cota)

    if mejor_solucion is None:
        return -1, None
    return mejor_valor, mejor_solucion


if __name__ == "__main__":
    print(laberinto_bt([[1, 1, 1], [1, 0, 1], [0, 0, 1]]))   # 4 movimientos

    lab_grande = [
        [1, 1, 1, 1, 1, 1],
        [1, 0, 1, 0, 1, 1],
        [1, 1, 1, 1, 0, 1],
        [0, 1, 0, 1, 1, 1],
        [1, 1, 1, 1, 0, 1],
        [1, 0, 1, 1, 1, 1],
    ]
    for nombre, cota, voraz in [("Básica", False, False), ("+ Cota", True, False), ("+ Voraz", True, True)]:
        res = laberinto_bt(lab_grande, usar_cota=cota, usar_voraz=voraz)
        print(nombre, "-> pasos:", res[0], "| llamadas:", llamadas)