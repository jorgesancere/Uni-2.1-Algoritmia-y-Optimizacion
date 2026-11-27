"""
Práctica 3.2.3: El coloreado de grafos (Vuelta atrás)

Codificación de la solución:
    Vector de longitud n donde solucion[v] es el color (0, 1, 2, ...) asignado al vértice v.

Estrategia voraz (cota pesimista):
    Recorrer los vértices en orden y asignar a cada uno el menor color disponible
    que no esté siendo usado por ninguno de sus vecinos ya coloreados.

Cota optimista:
    El máximo entre los colores ya empleados y el tamaño de una clique encontrada
    en el grafo (puesto que todos los vértices de una clique requieren colores distintos).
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


def cota_pesimista_coloreado(A):
    """Voraz: asigna a cada vértice el menor color disponible no usado por sus vecinos."""
    n = len(A)
    if n == 0:
        return 0
    colores = [-1] * n
    max_color = 0
    for v in range(n):
        prohibidos = []
        for u in range(n):
            if A[v][u] == 1 and colores[u] != -1:
                prohibidos.append(colores[u])
        color = 0
        while color in prohibidos:
            color += 1
        colores[v] = color
        if color > max_color:
            max_color = color
    return max_color + 1


def tamano_clique_voraz(A):
    """Busca un subgrafo completo (clique): se necesitan al menos tantos colores como su tamaño."""
    n = len(A)
    mayor_clique = 0
    for inicio in range(n):
        clique = [inicio]
        for v in range(n):
            if v == inicio:
                continue
            conectado_a_todos = True
            for u in clique:
                if A[v][u] == 0:
                    conectado_a_todos = False
                    break
            if conectado_a_todos:
                clique.append(v)
        if len(clique) > mayor_clique:
            mayor_clique = len(clique)
    return mayor_clique


def cota_optimista_coloreado(colores_usados, min_clique):
    """Mínimo total de colores que harán falta."""
    if colores_usados > min_clique:
        return colores_usados
    return min_clique


def es_color_valido(A, v, color, colores):
    """Comprueba que ningún vecino ya coloreado de v tenga ese mismo color."""
    for u in range(v):
        if A[v][u] == 1 and colores[u] == color:
            return False
    return True


def bt_coloreado(A, v, colores, colores_usados, min_clique, usar_cota):
    global mejor_valor, mejor_solucion, llamadas
    llamadas += 1
    n = len(A)

    if v == n:
        if mejora(colores_usados, mejor_valor, mejor_solucion):
            mejor_valor = colores_usados
            mejor_solucion = colores.copy()
        return

    if usar_cota:
        estimacion = cota_optimista_coloreado(colores_usados, min_clique)
        if not mejora(estimacion, mejor_valor, mejor_solucion):
            return

    for color in range(colores_usados + 1):
        if es_color_valido(A, v, color, colores):
            colores[v] = color
            nuevos_usados = colores_usados
            if color + 1 > nuevos_usados:
                nuevos_usados = color + 1
            bt_coloreado(A, v + 1, colores, nuevos_usados, min_clique, usar_cota)
    colores[v] = -1


def coloreado_bt(A, usar_cota=True, usar_voraz=True):
    """Devuelve (num_colores, lista_colores_por_vertice)."""
    global mejor_valor, mejor_solucion, llamadas
    n = len(A)
    if n == 0:
        return 0, []

    mejor_solucion = None
    llamadas = 0
    if usar_voraz:
        mejor_valor = cota_pesimista_coloreado(A)
    else:
        mejor_valor = INFINITO

    min_clique = tamano_clique_voraz(A)
    colores = [-1] * n
    bt_coloreado(A, 0, colores, 0, min_clique, usar_cota)

    return mejor_valor, mejor_solucion


if __name__ == "__main__":
    grafo = [[0, 0, 0, 1], [0, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0]]
    print(coloreado_bt(grafo))                    # (2, [0, 0, 1, 1])

    petersen = [
        [0, 1, 0, 0, 1, 1, 0, 0, 0, 0],
        [1, 0, 1, 0, 0, 0, 1, 0, 0, 0],
        [0, 1, 0, 1, 0, 0, 0, 1, 0, 0],
        [0, 0, 1, 0, 1, 0, 0, 0, 1, 0],
        [1, 0, 0, 1, 0, 0, 0, 0, 0, 1],
        [1, 0, 0, 0, 0, 0, 0, 1, 1, 0],
        [0, 1, 0, 0, 0, 0, 0, 0, 1, 1],
        [0, 0, 1, 0, 0, 1, 0, 0, 0, 1],
        [0, 0, 0, 1, 0, 1, 1, 0, 0, 0],
        [0, 0, 0, 0, 1, 0, 1, 1, 0, 0],
    ]
    for nombre, cota, voraz in [("Básica", False, False), ("+ Cota", True, False), ("+ Voraz", True, True)]:
        res = coloreado_bt(petersen, usar_cota=cota, usar_voraz=voraz)
        print(nombre, "-> colores:", res[0], "| llamadas:", llamadas)