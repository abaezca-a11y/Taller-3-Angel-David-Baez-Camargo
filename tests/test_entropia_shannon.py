"""Pruebas de entropía de Shannon (punto 9)."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src", "informacion"))

from entropia_shannon import frecuencias, probabilidades, entropia, comparar_entropias


def test_mensaje_totalmente_repetitivo_tiene_entropia_cero():
    assert entropia("AAAAAAAA") == 0.0


def test_mensaje_con_dos_simbolos_equiprobables_da_entropia_uno():
    # 4 'A' y 4 'B' -> p=0.5 cada uno -> H = 1 bit
    assert abs(entropia("AABBAABB") - 1.0) < 1e-9


def test_frecuencias_y_probabilidades_suman_correctamente():
    texto = "aabbbc"
    freqs = frecuencias(texto)
    assert freqs == {"a": 2, "b": 3, "c": 1}
    probs = probabilidades(texto)
    assert abs(sum(probs.values()) - 1.0) < 1e-9


def test_comparar_entropias_identifica_el_mas_variado():
    resultado = comparar_entropias("AAAAAAAA", "ABCDEFGH")
    assert resultado["entropia_texto2"] > resultado["entropia_texto1"]
    assert "segundo" in resultado["conclusion"].lower()


if __name__ == "__main__":
    test_mensaje_totalmente_repetitivo_tiene_entropia_cero()
    test_mensaje_con_dos_simbolos_equiprobables_da_entropia_uno()
    test_frecuencias_y_probabilidades_suman_correctamente()
    test_comparar_entropias_identifica_el_mas_variado()
    print("test_entropia_shannon: todas las pruebas pasaron")
