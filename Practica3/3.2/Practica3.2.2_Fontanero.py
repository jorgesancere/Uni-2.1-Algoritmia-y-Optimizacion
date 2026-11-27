"""
Práctica 3.2.2: El fontanero diligente (Vuelta atrás)

Codificación de la solución:
    Permutación de índices [pi(0), ..., pi(n-1)] indicando el orden en que
    se atienden las tareas. Se minimiza la suma de esperas y se devuelve la media.

Estrategia voraz (cota pesimista):
    Atender primero las reparaciones más cortas (orden ascendente de tiempos).

Cota optimista:
    Suma de esperas acumulada + suma mínima de esperas de las tareas pendientes
    si se atendieran de menor a mayor duración.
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


def ordenar_valores_asc(lista):
    """Devuelve una copia ordenada de menor a mayor."""
    pendientes = lista.copy()
    ordenada = []
    while pendientes:
        minimo = pendientes[0]
        for valor in pendientes:
            if valor < minimo:
                minimo = valor
        ordenada.append(minimo)
        pendientes.remove(minimo)
    return ordenada


def cota_pesimista_fontanero(tiempos):
    """Voraz: atender de menor a mayor duración. Devuelve la suma total de esperas."""
    acumulado = 0
    suma_esperas = 0
    for t in ordenar_valores_asc(tiempos):
        acumulado += t
        suma_esperas += acumulado
    return suma_esperas


def cota_optimista_fontanero(tiempos, usado, acumulado):
    """Mínima suma de esperas restante: ordenar las tareas pendientes de menor a mayor."""
    pendientes = []
    for i in range(len(tiempos)):
        if not usado[i]:
            pendientes.append(tiempos[i])

    suma_restante = 0
    tiempo_actual = acumulado
    for t in ordenar_valores_asc(pendientes):
        tiempo_actual += t
        suma_restante += tiempo_actual
    return suma_restante


def bt_fontanero(tiempos, k, acumulado, suma_esperas, usado, parcial, usar_cota):
    global mejor_valor, mejor_solucion, llamadas
    llamadas += 1
    n = len(tiempos)

    if k == n:
        if mejora(suma_esperas, mejor_valor, mejor_solucion):
            mejor_valor = suma_esperas
            mejor_solucion = parcial.copy()
        return

    if usar_cota:
        estimacion = suma_esperas + cota_optimista_fontanero(tiempos, usado, acumulado)
        if not mejora(estimacion, mejor_valor, mejor_solucion):
            return

    for i in range(n):
        if not usado[i]:
            usado[i] = True
            parcial[k] = i
            nuevo_acumulado = acumulado + tiempos[i]
            bt_fontanero(
                tiempos,
                k + 1,
                nuevo_acumulado,
                suma_esperas + nuevo_acumulado,
                usado,
                parcial,
                usar_cota,
            )
            usado[i] = False
            parcial[k] = -1


def fontanero_bt(tiempos, usar_cota=True, usar_voraz=True):
    """Devuelve (tiempo_medio_espera, orden_tareas)."""
    global mejor_valor, mejor_solucion, llamadas
    n = len(tiempos)
    if n == 0:
        return 0, []

    mejor_solucion = None
    llamadas = 0
    if usar_voraz:
        mejor_valor = cota_pesimista_fontanero(tiempos)
    else:
        mejor_valor = INFINITO

    usado = [False] * n
    parcial = [-1] * n
    bt_fontanero(tiempos, 0, 0, 0, usado, parcial, usar_cota)

    return mejor_valor / n, mejor_solucion


if __name__ == "__main__":
    print(fontanero_bt([5, 2, 8]))                # (8.0, [1, 0, 2])

    ejemplo = [9, 3, 7, 1, 5, 8, 2]
    for nombre, cota, voraz in [("Básica", False, False), ("+ Cota", True, False), ("+ Voraz", True, True)]:
        res = fontanero_bt(ejemplo, usar_cota=cota, usar_voraz=voraz)
        print(nombre, "-> resultado:", res, "| llamadas:", llamadas)