"""Pruebas de RSA de juguete (punto 2)."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src", "cripto"))

from rsa_juguete import demo_rsa, generar_llaves, cifrar, descifrar


def test_caso_obligatorio_del_taller():
    r = demo_rsa(p=61, q=53, e=17, mensaje=65)
    assert r["n"] == 3233
    assert r["phi"] == 3120
    assert r["d"] == 2753
    assert r["C"] == 2790
    assert r["M_recuperado"] == 65


def test_ciclo_completo_con_otros_primos():
    r = demo_rsa(p=17, q=23, e=7, mensaje=41)
    assert r["M_recuperado"] == 41


def test_rechaza_e_invalido():
    try:
        generar_llaves(p=61, q=53, e=10)  # mcd(10, 3120) != 1
        assert False, "Debió lanzar ValueError"
    except ValueError:
        pass


def test_cifrado_y_descifrado_son_inversos():
    llaves = generar_llaves(p=11, q=13, e=7)
    for mensaje in [5, 20, 99]:
        c = cifrar(mensaje, e=7, n=llaves["n"])
        assert descifrar(c, llaves["d"], llaves["n"]) == mensaje


if __name__ == "__main__":
    test_caso_obligatorio_del_taller()
    test_ciclo_completo_con_otros_primos()
    test_rechaza_e_invalido()
    test_cifrado_y_descifrado_son_inversos()
    print("test_rsa_juguete: todas las pruebas pasaron")
