def laberinto(L):
    """
    Codificación: secuencia de casillas (fila, col) desde (0,0) hasta (n-1,m-1).
    Valor = nº de movimientos = len(camino) - 1.
    Criterio voraz: desde la casilla actual, ir a la vecina accesible NO visitada
    más cercana a la meta (distancia Manhattan). Sin volver atrás.

    ¿Siempre encuentra solución? No: puede meterse en un callejón sin salida
    aunque exista camino (ver main).
    ¿Siempre óptimo? No: puede dar rodeos aunque llegue.
    """
    n, m = len(L), len(L[0])
    meta = (n - 1, m - 1)
    if L[0][0] == 0 or L[n - 1][m - 1] == 0:
        return None
    visitada = [[False] * m for x in range(n)]
    actual = (0, 0)
    visitada[0][0] = True
    camino = [actual]
    while actual != meta:
        f, c = actual
        mejor = None
        mejor_d = None
        for df, dc in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            nf, nc = f + df, c + dc
            if 0 <= nf < n and 0 <= nc < m and L[nf][nc] == 1 and not visitada[nf][nc]:
                d = abs(meta[0] - nf) + abs(meta[1] - nc)
                if mejor is None or d < mejor_d:
                    mejor, mejor_d = (nf, nc), d
        if mejor is None:
            return None            # atascado
        visitada[mejor[0]][mejor[1]] = True
        camino.append(mejor)
        actual = mejor
    return len(camino) - 1, camino



if __name__ == "__main__":

    print(laberinto([[1, 1], [0, 1]]))                    # (2, [(0,0),(0,1),(1,1)])
    print(laberinto([[0, 1], [1, 1]]))                    # None
    # atasca: el voraz baja a (1,0), que es callejón sin salida, aunque existe camino por la derecha
    print(laberinto([[1, 1, 1],
                     [1, 0, 1],
                     [0, 0, 1]]))                         # None
