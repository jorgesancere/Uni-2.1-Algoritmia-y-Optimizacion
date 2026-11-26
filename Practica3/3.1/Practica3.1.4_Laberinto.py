"""
Coloreado de grafos (estrategia voraz)

Codificación: vector de longitud n donde colores[v] es el color (0, 1, 2...)
del vértice v, numerados según las filas/columnas de la matriz de adyacencia.
El valor es el número de colores usados.

Criterio voraz: recorrer los vértices en orden y asignar a cada uno el
color más pequeño que no tenga ningún vecino ya coloreado.

¿Encuentra siempre solución? Sí. Un vértice tiene como mucho (grado) vecinos
coloreados, así que siempre hay un color libre entre los primeros grado+1.

¿Es siempre óptimo? No. Contraejemplo: camino 0-3-2-1 (edges 0-3, 3-2, 2-1).
Es bipartito, así que bastan 2 colores, pero el voraz en orden 0,1,2,3
da [0, 0, 1, 2], es decir, 3 colores.
"""


def colorear(A):
    n = len(A)
    if n == 0:
        return 0, []

    colores = [-1] * n               # -1 = todavía sin color

    for v in range(n):
        # colores prohibidos: los de los vecinos ya coloreados
        prohibidos = []
        for u in range(n):
            if A[v][u] == 1 and colores[u] != -1:
                prohibidos.append(colores[u])

        # el color más pequeño que no esté prohibido
        c = 0
        while c in prohibidos:
            c += 1
        colores[v] = c

    return max(colores) + 1, colores


if __name__ == "__main__":
    # Contraejemplo: camino 0-3-2-1
    A = [[0, 0, 0, 1],
         [0, 0, 1, 0],
         [0, 1, 0, 1],
         [1, 0, 1, 0]]
    print(colorear(A))               # (3, [0, 0, 1, 2]), el óptimo es 2

    # Triángulo: necesita 3 colores
    T = [[0, 1, 1],
         [1, 0, 1],
         [1, 1, 0]]
    print(colorear(T))               # (3, [0, 1, 2])

    print(colorear([]))              # (0, [])