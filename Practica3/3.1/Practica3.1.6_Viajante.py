
def viajante(D):
    """
    Codificación: ruta de vértices empezando y acabando en 0. Valor = coste total.
    D[i][j] == -1 significa que no hay arista.
    Criterio voraz (vecino más cercano): desde el vértice actual, ir al no visitado
    con arista de menor distancia; al final, volver al 0.

    ¿Siempre encuentra solución? No: puede quedarse sin vecinos no visitados
    conectados, o no existir la arista de vuelta al 0 (aunque exista ciclo).
    Con grafo completo sí (siempre hay arista a cualquier no visitado y al 0).
    ¿Siempre óptimo? No: en D2 (ver main) da 23 y el óptimo es 17.
    Con grafo dirigido, D no sería simétrica pero el algoritmo no cambia.
    """
    n = len(D)
    if n == 1:
        return 0, [0, 0]
    visitado = [False] * n
    visitado[0] = True
    ruta = [0]
    actual = 0
    total = 0
    for _ in range(n - 1):
        mejor = -1
        for j in range(n):
            if not visitado[j] and D[actual][j] != -1:
                if mejor == -1 or D[actual][j] < D[actual][mejor]:
                    mejor = j
        if mejor == -1:
            return None
        total += D[actual][mejor]
        visitado[mejor] = True
        ruta.append(mejor)
        actual = mejor
    if D[actual][0] == -1:
        return None
    total += D[actual][0]
    ruta.append(0)
    return total, ruta


if __name__ == "__main__":

    D = [[0, 2, 9, 10], [2, 0, 6, -1], [9, 6, 0, 3], [10, -1, 3, 0]]
    print(viajante(D))                                    # (21, [0, 1, 2, 3, 0])
    D2 = [[0, 7, 6, 8], [7, 0, 1, 8], [6, 1, 0, 1], [8, 8, 1, 0]]
    print(viajante(D2))                                   # (23, [0,2,1,3,0]); el óptimo es 17
    D3 = [[0, 1, -1], [1, 0, 1], [-1, 1, 0]]
    print(viajante(D3))           