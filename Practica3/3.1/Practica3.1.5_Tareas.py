def asignacion(B, W=None):
    """
    Codificación: vector a, a[i] = tarea asignada al trabajador i. Valor = coste total.
    Criterio voraz: trabajadores en orden; a cada uno, la tarea LIBRE (y permitida
    si hay W) de menor coste.

    ¿Siempre encuentra solución?
      - Sin W: sí (siempre queda una tarea libre para cada trabajador).
      - Con W: no. B=[[9,2,7],[6,4,3],[5,8,1]], W=[[1,0,1],[1,1,0],[0,1,1]]:
        el 0 coge la 2, el 1 coge la 1 y el 2 se queda sin tarea (None),
        aunque (0,1,2) es válida con coste 14.
    ¿Siempre óptimo? No. B=[[1,2],[1,100]]: voraz = 1+100 = 101, óptimo = 2+1 = 3.
    """
    n = len(B)
    ocupada = [False] * n
    a = []
    total = 0
    for i in range(n):
        mejor = -1
        for j in range(n):
            if ocupada[j]:
                continue
            if W is not None and W[i][j] != 1:
                continue
            if mejor == -1 or B[i][j] < B[i][mejor]:
                mejor = j
        if mejor == -1:
            return None
        ocupada[mejor] = True
        a.append(mejor)
        total += B[i][mejor]
    return total, a



if __name__ == "__main__":
    B = [[9, 2, 7], [6, 4, 3], [5, 8, 1]]
    print(asignacion(B))                                  # (10, [1, 2, 0]); el óptimo es 9
    print(asignacion(B, [[1, 0, 1], [1, 1, 0], [0, 1, 1]]))  # None (existe 14)
    print(asignacion([[1, 2], [1, 100]]))                 # (101, [0, 1]); óptimo 3
