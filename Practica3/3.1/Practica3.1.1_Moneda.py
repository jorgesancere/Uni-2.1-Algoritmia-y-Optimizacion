"""
Práctica 3.1: El cambio de monedas (estrategia voraz)

Codificación de la solución:
    Lista con las monedas elegidas, S = [s1, ..., sn]. El valor de la
    solución es len(S). Si el voraz no consigue formar M, devuelve None.

Criterio voraz:
    En cada paso, la moneda más grande que quepa en lo que queda por pagar.

¿Encuentra siempre solución cuando existe?
    No. Con C = {4, 3} y M = 6 coge el 4, le quedan 2 y se atasca,
    aunque 3 + 3 = 6. Si 1 pertenece a C, sí la encuentra siempre,
    porque el resto se cubre con monedas de 1.

¿Encuentra siempre la solución óptima?
    No. Con C = {1, 3, 4} y M = 6 da 4 + 1 + 1 (3 monedas), pero
    el óptimo es 3 + 3 (2 monedas). Sí lo es en sistemas como el
    euro (1, 2, 5, 10, 20, 50...).
"""


def ordenar_lista(lista_monedas):
    lista_monedas_temporal = list(set(lista_monedas))
    lista_ordenada = []
    while lista_monedas_temporal:
        valor_maximo = lista_monedas_temporal[0]
        for valor in lista_monedas_temporal:
            if valor > valor_maximo:
                valor_maximo = valor
        lista_ordenada.append(valor_maximo)
        lista_monedas_temporal.remove(valor_maximo)

    return lista_ordenada


def cambio_monedas(lista_monedas, total_enunciado):
    restante = total_enunciado
    solucion = []
    lista_monedas_ordenada = ordenar_lista(lista_monedas)
    for moneda in lista_monedas_ordenada:
        while restante >= moneda:
            solucion.append(moneda)
            restante -= moneda
    if restante == 0:
        return len(solucion), solucion
    else:
        return None


if __name__ == "__main__":
    print(cambio_monedas([1, 2, 5, 10], 28))   # (5, [10, 10, 5, 2, 1])
    print(cambio_monedas([2, 5], 3))           # None (no existe solución)
    print(cambio_monedas([4, 3], 6))           # None, pero 3+3 sí existe
    print(cambio_monedas([1, 3, 4], 6))        # (3, [4, 1, 1]); el óptimo es 2