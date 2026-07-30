"""Pruebas de simplificación booleana (punto 8)."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src", "boole"))

from simplificacion_booleana import (
    obtener_implicantes_primos,
    seleccionar_esenciales,
    simplificar,
    verificar_equivalencia,
)


def test_caso_sugerido_del_taller_da_C():
    expresion = simplificar([1, 3, 5, 7], n_vars=3, nombres_variables=["A", "B", "C"])
    assert expresion == "C"


def test_equivalencia_se_cumple_para_el_caso_sugerido():
    minterminos = [1, 3, 5, 7]
    primos = obtener_implicantes_primos(minterminos, n_vars=3)
    esenciales = seleccionar_esenciales(primos, minterminos)
    assert verificar_equivalencia(minterminos, 3, esenciales)


def test_funcion_constante_cero():
    # Ningún mintérmino -> la función nunca vale 1
    primos = obtener_implicantes_primos([], n_vars=3)
    esenciales = seleccionar_esenciales(primos, [])
    assert verificar_equivalencia([], 3, esenciales)


def test_funcion_de_cuatro_variables():
    minterminos = [0, 1, 2, 3, 8, 9, 10, 11]  # equivale a NOT B
    primos = obtener_implicantes_primos(minterminos, n_vars=4)
    esenciales = seleccionar_esenciales(primos, minterminos)
    assert verificar_equivalencia(minterminos, 4, esenciales)


if __name__ == "__main__":
    test_caso_sugerido_del_taller_da_C()
    test_equivalencia_se_cumple_para_el_caso_sugerido()
    test_funcion_constante_cero()
    test_funcion_de_cuatro_variables()
    print("test_simplificacion_booleana: todas las pruebas pasaron")
