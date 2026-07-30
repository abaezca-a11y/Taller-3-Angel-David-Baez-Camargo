"""Pruebas del cifrado César (punto 1)."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src", "cripto"))

from cifrado_cesar import cifrar, descifrar, fuerza_bruta


def test_cifrado_basico():
    assert cifrar("HOLA UNAL", 3) == "KROD XQDO"


def test_descifrado_recupera_original():
    original = "MATEMATICAS DISCRETAS"
    cifrado = cifrar(original, 11)
    assert descifrar(cifrado, 11) == original


def test_conserva_caracteres_no_alfabeticos():
    assert cifrar("Hola, mundo 123!", 5) == "Mtqf, rzsit 123!"


def test_fuerza_bruta_encuentra_la_clave_correcta():
    original = "TALLER TRES"
    k = 7
    cifrado = cifrar(original, k)
    candidatos = fuerza_bruta(cifrado)
    assert candidatos[k] == original


if __name__ == "__main__":
    test_cifrado_basico()
    test_descifrado_recupera_original()
    test_conserva_caracteres_no_alfabeticos()
    test_fuerza_bruta_encuentra_la_clave_correcta()
    print("test_cifrado_cesar: todas las pruebas pasaron")
