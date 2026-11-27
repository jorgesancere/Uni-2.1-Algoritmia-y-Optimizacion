"""
Práctica 3.2.1: Cambio de monedas (Vuelta atrás)

Codificación de la solución:
    Vector de longitud k donde solucion[j] indica cuántas monedas se usan
    del tipo monedas[j]. Si no existe solución, devuelve (-1, None).

Estrategia voraz (cota pesimista):
    Ordenar las monedas de mayor a menor y coger todas las que quepan de cada tipo.

Cota optimista:
    Monedas usadas hasta ahora + mínimo de monedas necesarias para cubrir el dinero
    restante suponiendo que todas tuvieran el valor de la moneda más grande disponible.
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


def ordenar_indices_desc(monedas):
    """Devuelve los índices de las monedas ordenados de mayor a menor valor."""
    pendientes = list(range(len(monedas)))
    orden = []
    while pendientes:
        idx_max = pendientes[0]
        for idx in pendientes:
            if monedas[idx] > monedas[idx_max]:
                idx_max = idx
        orden.append(idx_max)
        pendientes.remove(idx_max)
    return orden


def cota_pesimista_monedas(monedas, M):
    """Estrategia voraz: devuelve el nº de monedas o INFINITO si no logra formar M."""
    restante = M
    total_monedas = 0
    for idx in ordenar_indices_desc(monedas):
        valor_moneda = monedas[idx]
        total_monedas += restante // valor_moneda
        restante = restante % valor_moneda
    if restante == 0:
        return total_monedas
    return INFINITO


def cota_optimista_monedas(monedas, i, restante):
    """Mínimo de monedas que faltan suponiendo que todas valen como la mayor disponible."""
    if restante == 0:
        return 0
    if i >= len(monedas):
        return INFINITO

    mayor_moneda = monedas[i]
    for k in range(i + 1, len(monedas)):
        if monedas[k] > mayor_moneda:
            mayor_moneda = monedas[k]

    min_monedas = restante // mayor_moneda
    if restante % mayor_moneda != 0:
        min_monedas += 1
    return min_monedas


def bt_monedas(monedas_ord, i, restante, monedas_actuales, parcial, usar_cota):
    global mejor_valor, mejor_solucion, llamadas
    llamadas += 1

    if restante == 0:
        if mejora(monedas_actuales, mejor_valor, mejor_solucion):
            mejor_valor = monedas_actuales
            mejor_solucion = parcial.copy()
        return

    # Poda por factibilidad: no quedan más tipos de moneda y sigue faltando dinero
    if i == len(monedas_ord):
        return

    # Poda por cota optimista
    if usar_cota:
        estimacion = monedas_actuales + cota_optimista_monedas(monedas_ord, i, restante)
        if not mejora(estimacion, mejor_valor, mejor_solucion):
            return

    valor_moneda = monedas_ord[i]
    max_cantidad = restante // valor_moneda
    for cantidad in range(max_cantidad, -1, -1):
        parcial[i] = cantidad
        bt_monedas(
            monedas_ord,
            i + 1,
            restante - cantidad * valor_moneda,
            monedas_actuales + cantidad,
            parcial,
            usar_cota,
        )
    parcial[i] = 0


def cambio_monedas_bt(monedas, M, usar_cota=True, usar_voraz=True):
    """Devuelve (num_monedas, lista_cantidades) o (-1, None) si no hay solución."""
    global mejor_valor, mejor_solucion, llamadas
    mejor_solucion = None
    llamadas = 0
    if usar_voraz:
        mejor_valor = cota_pesimista_monedas(monedas, M)
    else:
        mejor_valor = INFINITO

    orden = ordenar_indices_desc(monedas)
    monedas_ord = []
    for idx in orden:
        monedas_ord.append(monedas[idx])

    parcial = [0] * len(monedas)
    bt_monedas(monedas_ord, 0, M, 0, parcial, usar_cota)

    if mejor_solucion is None:
        return -1, None

    # Devolvemos las cantidades en el orden original de entrada
    solucion_final = [0] * len(monedas)
    for pos in range(len(orden)):
        idx_original = orden[pos]
        solucion_final[idx_original] = mejor_solucion[pos]

    return mejor_valor, solucion_final


if __name__ == "__main__":
    print(cambio_monedas_bt([1, 3, 4], 6))        # (2, [0, 2, 0])
    print(cambio_monedas_bt([4, 3], 6))           # (2, [0, 2])
    print(cambio_monedas_bt([2, 5], 3))           # (-1, None)

    for nombre, cota, voraz in [("Básica", False, False), ("+ Cota", True, False), ("+ Voraz", True, True)]:
        res = cambio_monedas_bt([1, 3, 4, 7, 10], 43, usar_cota=cota, usar_voraz=voraz)
        print(nombre, "-> resultado:", res, "| llamadas:", llamadas)