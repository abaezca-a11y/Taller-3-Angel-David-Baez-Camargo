"""Pruebas del coloreo de grafos (punto 6)."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src", "grafos"))

from coloreo_examenes import colorear_voraz, es_coloreo_valido, agrupar_por_color, MATERIAS_UNAL


def test_coloreo_es_valido():
    colores = colorear_voraz(MATERIAS_UNAL)
    assert es_coloreo_valido(MATERIAS_UNAL, colores)


def test_usa_al_menos_dos_colores_en_grafo_con_aristas():
    colores = colorear_voraz(MATERIAS_UNAL)
    assert len(set(colores.values())) >= 2


def test_deteccion_de_coloreo_invalido():
    colores_malos = {nodo: 0 for nodo in MATERIAS_UNAL}  # todos el mismo color
    assert not es_coloreo_valido(MATERIAS_UNAL, colores_malos)


def test_agrupar_por_color_cubre_todos_los_nodos():
    colores = colorear_voraz(MATERIAS_UNAL)
    grupos = agrupar_por_color(colores)
    total_nodos_en_grupos = sum(len(materias) for materias in grupos.values())
    assert total_nodos_en_grupos == len(MATERIAS_UNAL)


if __name__ == "__main__":
    test_coloreo_es_valido()
    test_usa_al_menos_dos_colores_en_grafo_con_aristas()
    test_deteccion_de_coloreo_invalido()
    test_agrupar_por_color_cubre_todos_los_nodos()
    print("test_coloreo_examenes: todas las pruebas pasaron")
