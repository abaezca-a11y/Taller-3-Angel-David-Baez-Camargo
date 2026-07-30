"""
Idea matemática
----------------
Dijkstra mantiene, para cada vértice, la mejor distancia conocida
desde el origen. En cada paso extrae (con una cola de prioridad) el
vértice no procesado con menor distancia acumulada y "relaja" sus
aristas: si pasar por él mejora la distancia de un vecino, se
actualiza.

El algoritmo requiere pesos no negativos porque su correctitud se
basa en que, una vez que un vértice se extrae de la cola con su
distancia mínima, esa distancia ya no puede mejorar después: si
existiera un camino más corto pasando por vértices aún no
procesados, tendría que sumar al menos un peso más, y como todos los
pesos son >= 0, ese camino nunca sería más corto que el que ya se
fijó. Con pesos negativos esa garantía se rompe.

Un camino "óptimo" es aquel cuya suma de pesos de arista es mínima
entre todos los posibles caminos que conectan origen y destino.
"""

import heapq
from typing import Dict, List, Tuple


def dijkstra(grafo: Dict[str, Dict[str, float]], origen: str, destino: str) -> Tuple[float, List[str]]:
    """Calcula la distancia mínima y la ruta entre `origen` y `destino`. """
    if origen not in grafo or destino not in grafo:
        raise ValueError("El origen o el destino no existen en el grafo")

    distancias = {nodo: float("inf") for nodo in grafo}
    distancias[origen] = 0
    predecesor = {nodo: None for nodo in grafo}

    cola = [(0, origen)]
    visitados = set()

    while cola:
        distancia_actual, nodo_actual = heapq.heappop(cola)

        if nodo_actual in visitados:
            continue
        visitados.add(nodo_actual)

        if nodo_actual == destino:
            break

        for vecino, peso in grafo[nodo_actual].items():
            if peso < 0:
                raise ValueError("Dijkstra no admite pesos negativos")
            nueva_distancia = distancia_actual + peso
            if nueva_distancia < distancias[vecino]:
                distancias[vecino] = nueva_distancia
                predecesor[vecino] = nodo_actual
                heapq.heappush(cola, (nueva_distancia, vecino))

    if distancias[destino] == float("inf"):
        return float("inf"), []

    ruta = []
    paso = destino
    while paso is not None:
        ruta.insert(0, paso)
        paso = predecesor[paso]

    return distancias[destino], ruta


# 8 localidades de Bogotá como vértices, 12 conexiones
# ponderadas (tiempos de viaje en minutos, valores ficticios).
RED_BOGOTA = {
    "Usaquen":      {"Chapinero": 6, "Suba": 9},
    "Chapinero":    {"Usaquen": 6, "Centro": 4, "Teusaquillo": 5},
    "Suba":         {"Usaquen": 9, "Engativa": 7, "Teusaquillo": 10},
    "Centro":       {"Chapinero": 4, "Teusaquillo": 3, "SanCristobal": 8},
    "Teusaquillo":  {"Chapinero": 5, "Suba": 10, "Centro": 3, "Kennedy": 6, "Engativa": 4},
    "Engativa":     {"Suba": 7, "Teusaquillo": 4, "Kennedy": 5},
    "Kennedy":      {"Teusaquillo": 6, "Engativa": 5, "SanCristobal": 7},
    "SanCristobal": {"Centro": 8, "Kennedy": 7},
}


if __name__ == "__main__":
    print("=== Punto 4: Ruta más corta (Dijkstra) ===\n")

    for origen, destino in [
        ("Usaquen", "SanCristobal"),
        ("Suba", "Kennedy"),
        ("Chapinero", "Engativa"),
    ]:
        distancia, ruta = dijkstra(RED_BOGOTA, origen, destino)
        print(f"{origen} -> {destino}: distancia = {distancia}, ruta = {' -> '.join(ruta)}")
