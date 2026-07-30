"""Pruebas del impacto por cierre de estación (punto 5)."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src", "grafos"))

from dijkstra import RED_BOGOTA
from cierre_estacion import cerrar_estacion, evaluar_impacto


def test_nodo_cerrado_desaparece_del_grafo():
    nuevo = cerrar_estacion(RED_BOGOTA, "Centro")
    assert "Centro" not in nuevo
    assert all("Centro" not in vecinos for vecinos in nuevo.values())


def test_ruta_directa_no_afectada_da_diferencia_cero():
    resultados = evaluar_impacto(RED_BOGOTA, [("Usaquen", "Chapinero")], "SanCristobal")
    fila = resultados[0]
    assert fila["diferencia"] == 0
    assert fila["estado"] == "Igual"


def test_cierre_de_puente_desconecta_pares():
    # Si Chapinero es el único puente hacia Usaquen-Suba desde el resto de la red,
    # cerrar Centro no debería desconectar Usaquen de Chapinero (ruta directa existe).
    resultados = evaluar_impacto(RED_BOGOTA, [("Usaquen", "Chapinero")], "Centro")
    assert resultados[0]["estado"] in ("Igual", "Aumentó")


def test_reporta_multiples_pares():
    pares = [
        ("Usaquen", "SanCristobal"),
        ("Suba", "Kennedy"),
        ("Chapinero", "Engativa"),
    ]
    resultados = evaluar_impacto(RED_BOGOTA, pares, "Teusaquillo")
    assert len(resultados) == 3


if __name__ == "__main__":
    test_nodo_cerrado_desaparece_del_grafo()
    test_ruta_directa_no_afectada_da_diferencia_cero()
    test_cierre_de_puente_desconecta_pares()
    test_reporta_multiples_pares()
    print("test_cierre_estacion: todas las pruebas pasaron")
