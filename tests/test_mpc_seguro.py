"""Pruebas del MPC básico (punto 3)."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src", "cripto"))

from mpc_seguro import calcular_promedio_seguro, repartir_secreto, MODULO_POR_DEFECTO


def test_caso_del_taller():
    r = calcular_promedio_seguro([40, 35, 50, 25])
    assert r["suma_total"] == 150
    assert r["promedio"] == 37.5


def test_lista_de_tamano_distinto():
    r = calcular_promedio_seguro([10, 20, 30])
    assert r["suma_total"] == 60
    assert r["promedio"] == 20.0


def test_rechaza_notas_fuera_de_rango():
    try:
        calcular_promedio_seguro([40, 60])  # 60 no está entre 0 y 50
        assert False, "Debió lanzar ValueError"
    except ValueError:
        pass


def test_reparto_reconstruye_el_valor_original():
    for x in [0, 25, 50]:
        s1, s2, s3 = repartir_secreto(x, MODULO_POR_DEFECTO)
        assert (s1 + s2 + s3) % MODULO_POR_DEFECTO == x


if __name__ == "__main__":
    test_caso_del_taller()
    test_lista_de_tamano_distinto()
    test_rechaza_notas_fuera_de_rango()
    test_reparto_reconstruye_el_valor_original()
    print("test_mpc_seguro: todas las pruebas pasaron")
