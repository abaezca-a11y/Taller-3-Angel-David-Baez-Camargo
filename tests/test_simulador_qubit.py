"""Pruebas del simulador de un qubit (punto 10)."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src", "cuantica"))

from simulador_qubit import Qubit


def test_x_invierte_el_estado_base():
    q = Qubit(1 + 0j, 0 + 0j)
    q.aplicar_x()
    assert q.probabilidades() == {"0": 0.0, "1": 1.0}


def test_hadamard_da_probabilidades_50_50():
    q = Qubit(1 + 0j, 0 + 0j)
    q.aplicar_h()
    probs = q.probabilidades()
    assert abs(probs["0"] - 0.5) < 1e-6
    assert abs(probs["1"] - 0.5) < 1e-6


def test_doble_hadamard_regresa_al_estado_original():
    q = Qubit(1 + 0j, 0 + 0j)
    q.aplicar_h()
    q.aplicar_h()
    probs = q.probabilidades()
    assert abs(probs["0"] - 1.0) < 1e-6
    assert abs(probs["1"] - 0.0) < 1e-6


def test_estado_invalido_lanza_error():
    try:
        Qubit(1 + 0j, 1 + 0j)  # |1|^2 + |1|^2 = 2, no cumple el axioma
        assert False, "Debió lanzar ValueError"
    except ValueError:
        pass


def test_simulacion_de_mediciones_respeta_las_probabilidades():
    q = Qubit(1 + 0j, 0 + 0j)
    q.aplicar_h()
    conteo = q.simular_mediciones(2000)
    # con 2000 tiradas y 50/50 real, se espera un reparto cercano a la mitad
    assert 800 < conteo["0"] < 1200
    assert 800 < conteo["1"] < 1200


if __name__ == "__main__":
    test_x_invierte_el_estado_base()
    test_hadamard_da_probabilidades_50_50()
    test_doble_hadamard_regresa_al_estado_original()
    test_estado_invalido_lanza_error()
    test_simulacion_de_mediciones_respeta_las_probabilidades()
    print("test_simulador_qubit: todas las pruebas pasaron")
