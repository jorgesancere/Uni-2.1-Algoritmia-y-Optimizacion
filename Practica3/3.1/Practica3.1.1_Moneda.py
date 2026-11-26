import random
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
            restante-= moneda
    if restante == 0:
        return len(solucion), solucion
    else:
        return None


if __name__ == "__main__":
    # Casos a mano
    print(cambio_monedas([1, 2, 5, 10], 28))   # (5, [10, 10, 5, 2, 1])
    print(cambio_monedas([1, 2, 5, 10], 0))    # (0, [])
    print(cambio_monedas([2, 5], 3))           # None (no hay solución real)
    print(cambio_monedas([4, 3], 6))           # None, pero 3+3 sí existe
    print(cambio_monedas([1, 3, 4], 6))        # (3, [4, 1, 1]), el óptimo es 2

    # Búsqueda automática de contraejemplos
    for _ in range(10000):
        C = random.sample(range(1, 15), random.randint(1, 4))
        M = random.randint(1, 30)
        v = cambio_monedas(C, M)
        e = cambio_monedas(C, M)
        if (v is None) != (e is None) or (v and v[0] != e):
            print(f"Contraejemplo: C={sorted(C)}, M={M}, voraz={v}, óptimo={e}")
            break