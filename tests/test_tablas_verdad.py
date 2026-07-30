"""Pruebas de tablas de verdad (punto 7)."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src", "boole"))

from tablas_verdad import expresion_1, expresion_2, expresion_3, generar_tabla


def test_expresion_1_puntual():
    assert expresion_1(True, True, False, True) is True   # (T and T) or (not F) -> True
    assert expresion_1(False, False, True, True) is False  # (F and F) or (not T) -> False


def test_expresion_2_es_xor_and_c():
    assert expresion_2(True, False, True, True) is True   # XOR=True, C=True
    assert expresion_2(True, True, True, True) is False   # XOR=False


def test_expresion_3_puntual():
    assert expresion_3(False, False, True, True) is False  # (F or F) -> False
    assert expresion_3(True, False, False, True) is False  # (T or F) and (F or F) -> False


def test_tabla_tiene_16_filas():
    tabla = generar_tabla(expresion_1)
    assert len(tabla) == 16


if __name__ == "__main__":
    test_expresion_1_puntual()
    test_expresion_2_es_xor_and_c()
    test_expresion_3_puntual()
    test_tabla_tiene_16_filas()
    print("test_tablas_verdad: todas las pruebas pasaron")
