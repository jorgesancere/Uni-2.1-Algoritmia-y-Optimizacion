"""
Práctica 3.2.5: La asignación de tareas (Vuelta atrás)

Codificación de la solución:
    Vector de longitud n donde solucion[i] es la tarea (0..n-1) asignada al trabajador i.
    Si no existe asignación válida (con matriz de compatibilidad W), devuelve (-1, None).

Estrategia voraz (cota pesimista):
    Asignar a cada trabajador por orden su tarea libre y permitida de menor coste.

Cota optimista:
    Coste acumulado + el máximo entre:
      - La suma de los costes mínimos disponibles de cada trabajador pendiente.
      - La suma de los costes mínimos disponibles de cada tarea libre.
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


def cota_pesimista_asignacion(B, W=None):
    """Voraz: cada trabajador elige su tarea libre más barata."""
    n = len(B)
    ocupada = [False] * n
    coste_total = 0
    for i in range(n):
        mejor_tarea = -1
        for j in range(n):
            if ocupada[j]:
                continue
            if W is not None and W[i][j] != 1:
                continue
            if mejor_tarea == -1 or B[i][j] < B[i][mejor_tarea]:
                mejor_tarea = j
        if mejor_tarea == -1:
            return INFINITO
        ocupada[mejor_tarea] = True
        coste_total += B[i][mejor_tarea]
    return coste_total


def cota_optimista_asignacion(B, W, ocupada, i):
    """
    Mínimo coste posible para los trabajadores restantes (desde i hasta n-1).
    Calcula el mínimo por filas (trabajadores) y por columnas (tareas) y toma el mayor.
    """
    n = len(B)

    suma_filas = 0
    for k in range(i, n):
        minimo = INFINITO
        for j in range(n):
            if not ocupada[j] and (W is None or W[k][j] == 1):
                if B[k][j] < minimo:
                    minimo = B[k][j]
        if minimo == INFINITO:
            return INFINITO
        suma_filas += minimo

    suma_columnas = 0
    for j in range(n):
        if ocupada[j]:
            continue
        minimo = INFINITO
        for k in range(i, n):
            if W is None or W[k][j] == 1:
                if B[k][j] < minimo:
                    minimo = B[k][j]
        if minimo == INFINITO:
            return INFINITO
        suma_columnas += minimo

    if suma_filas > suma_columnas:
        return suma_filas
    return suma_columnas


def bt_asignacion(B, W, i, coste_actual, ocupada, parcial, usar_cota):
    global mejor_valor, mejor_solucion, llamadas
    llamadas += 1
    n = len(B)

    if i == n:
        if mejora(coste_actual, mejor_valor, mejor_solucion):
            mejor_valor = coste_actual
            mejor_solucion = parcial.copy()
        return

    if usar_cota:
        estimacion = coste_actual + cota_optimista_asignacion(B, W, ocupada, i)
        if not mejora(estimacion, mejor_valor, mejor_solucion):
            return

    for j in range(n):
        if ocupada[j]:
            continue
        if W is not None and W[i][j] != 1:
            continue
        ocupada[j] = True
        parcial[i] = j
        bt_asignacion(B, W, i + 1, coste_actual + B[i][j], ocupada, parcial, usar_cota)
        ocupada[j] = False
        parcial[i] = -1


def asignacion_bt(B, W=None, usar_cota=True, usar_voraz=True):
    """Devuelve (coste_minimo, lista_tareas_asignadas) o (-1, None) si no hay solución."""
    global mejor_valor, mejor_solucion, llamadas
    n = len(B)
    if n == 0:
        return 0, []

    mejor_solucion = None
    llamadas = 0
    if usar_voraz:
        mejor_valor = cota_pesimista_asignacion(B, W)
    else:
        mejor_valor = INFINITO

    ocupada = [False] * n
    parcial = [-1] * n
    bt_asignacion(B, W, 0, 0, ocupada, parcial, usar_cota)

    if mejor_solucion is None:
        return -1, None
    return mejor_valor, mejor_solucion


if __name__ == "__main__":
    B = [[9, 2, 7], [6, 4, 3], [5, 8, 1]]
    print(asignacion_bt(B))                                     # (9, [1, 0, 2])
    print(asignacion_bt(B, [[1, 0, 1], [1, 1, 0], [0, 1, 1]]))  # (14, [0, 1, 2])
    print(asignacion_bt(B, [[1, 0, 0], [1, 0, 0], [0, 1, 1]]))  # (-1, None)

    B_grande = [
        [12, 7, 9, 4, 15, 8, 11],
        [6, 14, 3, 10, 8, 5, 9],
        [11, 5, 13, 7, 4, 12, 6],
        [8, 9, 6, 15, 11, 3, 14],
        [14, 4, 10, 6, 9, 13, 5],
        [5, 11, 8, 12, 7, 6, 10],
        [9, 8, 12, 5, 10, 14, 7],
    ]
    for nombre, cota, voraz in [("Básica", False, False), ("+ Cota", True, False), ("+ Voraz", True, True)]:
        res = asignacion_bt(B_grande, usar_cota=cota, usar_voraz=voraz)
        print(nombre, "-> resultado:", res, "| llamadas:", llamadas)