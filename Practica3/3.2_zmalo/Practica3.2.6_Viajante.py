"""
Práctica 3.2.6: El viajante de comercio (Vuelta atrás)

Codificación de la solución:
    Secuencia de ciudades [0, c1, ..., c_{n-1}, 0] que visita todas una sola vez
    y regresa al origen. Si no existe ciclo hamiltoniano válido, devuelve (-1, None).

Estrategia voraz (cota pesimista):
    Heurística del vecino más cercano: avanzar siempre a la ciudad no visitada
    conectada de menor distancia y regresar al origen al final.

Cota optimista:
    Coste acumulado + suma de la arista de salida más barata desde la ciudad actual
    y desde cada ciudad pendiente hacia otra ciudad pendiente o hacia el origen (0).
"""

INFINITO = float("inf")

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


def cota_pesimista_viajante(D):
    """Voraz (vecino más cercano): va siempre a la ciudad no visitada más próxima."""
    n = len(D)
    visitado = [False] * n
    visitado[0] = True
    actual = 0
    coste_total = 0

    for _ in range(n - 1):
        mejor_ciudad = -1
        for j in range(n):
            if not visitado[j] and D[actual][j] != -1:
                if mejor_ciudad == -1 or D[actual][j] < D[actual][mejor_ciudad]:
                    mejor_ciudad = j
        if mejor_ciudad == -1:
            return INFINITO
        coste_total += D[actual][mejor_ciudad]
        visitado[mejor_ciudad] = True
        actual = mejor_ciudad

    if D[actual][0] == -1:
        return INFINITO
    return coste_total + D[actual][0]


def cota_optimista_viajante(D, actual, visitado):
    """
    Mínimo coste para cerrar el ciclo: suma la arista de salida más barata
    desde la ciudad actual y desde cada ciudad aún no visitada (hacia pendientes o hacia 0).
    """
    n = len(D)
    pendientes = []
    for u in range(n):
        if not visitado[u]:
            pendientes.append(u)

    destinos = pendientes + [0]
    origenes = [actual] + pendientes
    coste_minimo_restante = 0

    for u in origenes:
        min_salida = INFINITO
        for v in destinos:
            if v != u and D[u][v] != -1:
                if D[u][v] < min_salida:
                    min_salida = D[u][v]
        if min_salida == INFINITO:
            return INFINITO
        coste_minimo_restante += min_salida

    return coste_minimo_restante


def bt_viajante(D, actual, coste_actual, visitado, ruta, usar_cota):
    global mejor_valor, mejor_solucion, llamadas
    llamadas += 1
    n = len(D)

    if len(ruta) == n:
        if D[actual][0] != -1:
            coste_total = coste_actual + D[actual][0]
            if mejora(coste_total, mejor_valor, mejor_solucion):
                mejor_valor = coste_total
                mejor_solucion = ruta + [0]
        return

    if usar_cota:
        estimacion = coste_actual + cota_optimista_viajante(D, actual, visitado)
        if not mejora(estimacion, mejor_valor, mejor_solucion):
            return

    for j in range(n):
        if not visitado[j] and D[actual][j] != -1:
            visitado[j] = True
            ruta.append(j)
            bt_viajante(D, j, coste_actual + D[actual][j], visitado, ruta, usar_cota)
            ruta.pop()
            visitado[j] = False


def viajante_bt(D, usar_cota=True, usar_voraz=True):
    """Devuelve (coste_minimo, ruta_completa) o (-1, None) si no existe ciclo."""
    global mejor_valor, mejor_solucion, llamadas
    n = len(D)
    if n == 0:
        return 0, []
    if n == 1:
        return 0, [0, 0]

    mejor_solucion = None
    llamadas = 0
    if usar_voraz:
        mejor_valor = cota_pesimista_viajante(D)
    else:
        mejor_valor = INFINITO

    visitado = [False] * n
    visitado[0] = True
    bt_viajante(D, 0, 0, visitado, [0], usar_cota)

    if mejor_solucion is None:
        return -1, None
    return mejor_valor, mejor_solucion


if __name__ == "__main__":
    D = [[0, 2, 9, 10], [2, 0, 6, -1], [9, 6, 0, 3], [10, -1, 3, 0]]
    print(viajante_bt(D))                                       # (21, [0, 1, 2, 3, 0])

    D_grande = [
        [0, 12, 10, 19, 8, 15, 7],
        [12, 0, 3, 7, 2, 11, 9],
        [10, 3, 0, 6, 20, 4, 14],
        [19, 7, 6, 0, 4, 8, 13],
        [8, 2, 20, 4, 0, 5, 16],
        [15, 11, 4, 8, 5, 0, 6],
        [7, 9, 14, 13, 16, 6, 0],
    ]
    for nombre, cota, voraz in [("Básica", False, False), ("+ Cota", True, False), ("+ Voraz", True, True)]:
        res = viajante_bt(D_grande, usar_cota=cota, usar_voraz=voraz)
        print(nombre, "-> resultado:", res, "| llamadas:", llamadas)