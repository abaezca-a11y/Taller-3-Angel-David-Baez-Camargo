import copy
from typing import Dict, List, Tuple

from dijkstra import dijkstra, RED_BOGOTA


def cerrar_estacion(grafo: Dict[str, Dict[str, float]], nodo: str) -> Dict[str, Dict[str, float]]:
    """Devuelve una copia del grafo sin el nodo indicado ni sus aristas."""
    grafo_nuevo = copy.deepcopy(grafo)
    grafo_nuevo.pop(nodo, None)
    for vecinos in grafo_nuevo.values():
        vecinos.pop(nodo, None)
    return grafo_nuevo


def evaluar_impacto(
    grafo: Dict[str, Dict[str, float]],
    pares: List[Tuple[str, str]],
    nodo_cerrado: str,
) -> List[Dict]:
    """Compara distancias antes/después de cerrar `nodo_cerrado` para cada par."""
    grafo_afectado = cerrar_estacion(grafo, nodo_cerrado)
    filas = []

    for origen, destino in pares:
        if origen == nodo_cerrado or destino == nodo_cerrado:
            filas.append({
                "origen": origen, "destino": destino,
                "antes": None, "despues": None,
                "diferencia": "N/A", "estado": "Nodo cerrado es parte del par",
            })
            continue

        dist_antes, _ = dijkstra(grafo, origen, destino)
        dist_despues, _ = dijkstra(grafo_afectado, origen, destino)

        if dist_despues == float("inf"):
            diferencia, estado = "N/A", "Desconectado"
        elif dist_antes == float("inf"):
            diferencia, estado = "N/A", "Ya estaba desconectado"
        else:
            diferencia = dist_despues - dist_antes
            estado = "Aumentó" if diferencia > 0 else ("Igual" if diferencia == 0 else "Disminuyó")

        filas.append({
            "origen": origen, "destino": destino,
            "antes": dist_antes, "despues": dist_despues,
            "diferencia": diferencia, "estado": estado,
        })

    return filas


if __name__ == "__main__":
    print("=== Punto 5: Impacto por cierre de una estación ===\n")

    nodo_cerrado = "Teusaquillo"
    pares = [
        ("Usaquen", "SanCristobal"),
        ("Suba", "Kennedy"),
        ("Chapinero", "Engativa"),
        ("Centro", "Kennedy"),
        ("Usaquen", "Kennedy"),
    ]

    print(f"Estación cerrada: {nodo_cerrado}\n")
    resultados = evaluar_impacto(RED_BOGOTA, pares, nodo_cerrado)

    encabezado = f"{'Origen':<14}{'Destino':<14}{'Antes':<10}{'Después':<10}{'Diferencia':<12}{'Estado'}"
    print(encabezado)
    print("-" * len(encabezado))
    for fila in resultados:
        antes = fila["antes"] if fila["antes"] is not None else "-"
        despues = fila["despues"] if fila["despues"] is not None else "-"
        print(f"{fila['origen']:<14}{fila['destino']:<14}{str(antes):<10}{str(despues):<10}{str(fila['diferencia']):<12}{fila['estado']}")
