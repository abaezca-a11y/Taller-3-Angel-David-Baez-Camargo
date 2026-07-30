"""Pruebas de Dijkstra (punto 4)."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src", "grafos"))

from dijkstra import dijkstra, RED_BOGOTA


def test_ruta_directa_conocida():
    distancia, ruta = dijkstra(RED_BOGOTA, "Usaquen", "Chapinero")
    assert distancia == 6
    assert ruta == ["Usaquen", "Chapinero"]


def test_ruta_con_varios_saltos():
    distancia, ruta = dijkstra(RED_BOGOTA, "Usaquen", "SanCristobal")
    assert distancia == 18
    assert ruta[0] == "Usaquen"
    assert ruta[-1] == "SanCristobal"


def test_nodo_inexistente_lanza_error():
    try:
        dijkstra(RED_BOGOTA, "Usaquen", "NoExiste")
        assert False, "Debió lanzar ValueError"
    except ValueError:
        pass


def test_mismo_origen_y_destino():
    distancia, ruta = dijkstra(RED_BOGOTA, "Centro", "Centro")
    assert distancia == 0
    assert ruta == ["Centro"]


if __name__ == "__main__":
    test_ruta_directa_conocida()
    test_ruta_con_varios_saltos()
    test_nodo_inexistente_lanza_error()
    test_mismo_origen_y_destino()
    print("test_dijkstra: todas las pruebas pasaron")
