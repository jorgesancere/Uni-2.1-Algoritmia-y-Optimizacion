"""
PLANTILLA DE EXAMEN: vuelta atrás + cotas + voraz (problema de MINIMIZAR)

Orden recomendado para escribirla en el examen:
    1) cota pesimista (tu voraz)   2) cota optimista   3) backtracking   4) función principal

Las cabeceras exactas las da el enunciado: tú rellenas el cuerpo.

SI EL PROBLEMA ES DE MAXIMIZAR, se invierte todo:
    - best["cost"] empieza en -np.inf (o 0), no en np.inf
    - la cota optimista es un TECHO: lo máximo que podría dar la rama
    - se poda si cota <= best["cost"]   (en vez de >=)
    - una solución mejora si su valor es MAYOR
    - el voraz da el SUELO inicial

ERRORES TÍPICOS (revisa antes de entregar):
    [ ] append sin pop (o marcar sin desmarcar)
    [ ] best["solution"] = sol  -> debe ser sol.copy()
    [ ] el voraz falla y se guarda el -1 como coste -> debe quedar en np.inf
    [ ] cota optimista que SUPERA el óptimo (poda ramas buenas sin dar error)
    [ ] olvidar el caso sin solución -> devolver (-1, None)
    [ ] la recursiva no es recursiva (invalida el ejercicio)
"""
import numpy as np


# ---------------------------------------------------------------------
# 1) COTA PESIMISTA = tu voraz de la 3.1, devolviendo coste y solución
# ---------------------------------------------------------------------
def calcular_cota_pesimista(datos):
    # construir una solución con el criterio voraz (sin volver atrás)
    # si se atasca:  return -1, None
    # si termina:    return coste, solucion    <- MISMO formato que la solución final
    pass


# ---------------------------------------------------------------------
# 2) COTA OPTIMISTA = lo que llevo + lo MÍNIMO que puede faltar
#    Truco: relajar una restricción y tomar el mínimo. Nunca debe superar el óptimo.
# ---------------------------------------------------------------------
def calcular_cota_optimista(datos, estado, coste_actual):
    # si la rama es imposible (algo se quedó sin opciones):  return np.inf
    # return coste_actual + minimo_que_falta
    pass


# ---------------------------------------------------------------------
# 3) VUELTA ATRÁS (recursiva)
# ---------------------------------------------------------------------
def backtracking(datos, nivel, sol, coste, best, usar_cota=True):
    best["iters"] += 1

    # (a) CASO BASE: solución completa
    if nivel == len(datos):                       # la condición depende del problema
        if coste < best["cost"]:
            best["cost"] = coste
            best["solution"] = sol.copy()
        return

    # (b) PODA POR COTA: ni en el mejor de los casos mejoro lo que ya tengo
    if usar_cota:
        cota = calcular_cota_optimista(datos, sol, coste)
        if cota >= best["cost"]:
            return

    # (c) BUCLE DE DECISIONES
    for opcion in []:                             # las opciones de este nivel
        # poda por factibilidad: si la opción no es válida -> continue
        sol.append(opcion)                        # HACER (y marcar lo que se use)
        backtracking(datos, nivel + 1, sol, coste, best, usar_cota)   # coste + lo que cueste la opción
        sol.pop()                                 # DESHACER (y desmarcar)


# ---------------------------------------------------------------------
# 4) FUNCIÓN PRINCIPAL
# ---------------------------------------------------------------------
def problema_backtracking(datos, usar_cota=True, usar_voraz=True, mostrar_llamadas=False):
    best = {"solution": None, "cost": np.inf, "iters": 0}

    if usar_voraz:
        coste, sol = calcular_cota_pesimista(datos)
        if coste != -1:                           # OJO: si falló, NO guardar el -1
            best["cost"] = coste
            best["solution"] = sol

    backtracking(datos, 0, [], 0, best, usar_cota)

    if mostrar_llamadas:
        print("Llamadas recursivas:", best["iters"])

    if best["solution"] is None:
        return -1, None
    return best["cost"], best["solution"]