def fontanero(tiempos):
    n = len(tiempos)
    if n == 0:
        return 0, []

    # 1. Ordenar los ÍNDICES por tiempo creciente (selección del mínimo)
    #lista de indices pendientes
    pendientes = list(range(n))
    orden = []
    while pendientes:
        mejor = pendientes[0]
        for i in pendientes:
            if tiempos[i] < tiempos[mejor]:
                mejor = i
        orden.append(mejor)
        pendientes.remove(mejor)

    # 2. Calcular las esperas acumuladas
    acumulado = 0
    suma_esperas = 0
    for i in orden:
        acumulado += tiempos[i]       # E_k: tiempo hasta acabar esta tarea
        suma_esperas += acumulado

    return suma_esperas / n, orden    # media (o suma_esperas si lo piden)


if __name__ == "__main__":
    print(fontanero([5, 2, 8]))   # (8.0, [1, 0, 2])
    print(fontanero([3, 3, 1]))   # (4.0, [2, 0, 1])
    print(fontanero([]))          # (0, [])