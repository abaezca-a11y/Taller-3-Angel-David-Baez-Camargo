"""
Idea matemática
----------------
Un bit clásico solo puede valer 0 o 1. Un qubit se representa como un
vector de dos amplitudes complejas:

    |psi> = alpha |0> + beta |1>,   con  |alpha|^2 + |beta|^2 = 1

|alpha|^2 y |beta|^2 son las probabilidades de observar 0 o 1 al
medir. Las compuertas cuánticas son matrices 2x2 que transforman ese
vector:

    X = [[0, 1], [1, 0]]              -- intercambia |0> y |1> (como un NOT)
    Z = [[1, 0], [0, -1]]             -- invierte la fase de |1>
    H = (1/√2) [[1, 1], [1, -1]]      -- crea superposición 50/50 a partir de un estado base

Simular la medición no significa resolver una ecuación determinista:
se generan `n` números aleatorios y se cuenta cuántos "caen" en cada
resultado según las probabilidades |alpha|^2 y |beta|^2. Con un
computador cuántico real, en cambio, la medición es un proceso físico
que colapsa el estado de verdad y solo se puede observar una vez por
cada preparación del qubit; aquí solo se imita estadísticamente ese
comportamiento con un generador de números pseudoaleatorios.
"""

import cmath
import random
from typing import Dict


class Qubit:
    """Representa un qubit como un vector (alpha, beta) de amplitudes complejas."""

    def __init__(self, alpha: complex = 1 + 0j, beta: complex = 0 + 0j):
        norma_cuadrada = abs(alpha) ** 2 + abs(beta) ** 2
        if abs(norma_cuadrada - 1.0) > 1e-6:
            raise ValueError("Las amplitudes deben cumplir |alpha|^2 + |beta|^2 = 1")
        self.alpha = alpha
        self.beta = beta

    def aplicar_x(self) -> None:
        """intercambia las amplitudes de |0> y |1>."""
        self.alpha, self.beta = self.beta, self.alpha

    def aplicar_z(self) -> None:
        """invierte el signo de la amplitud de |1>."""
        self.beta = -self.beta

    def aplicar_h(self) -> None:
        """crea (o deshace) una superposición equitativa."""
        inv_raiz_2 = 1.0 / cmath.sqrt(2)
        alpha_nuevo = inv_raiz_2 * (self.alpha + self.beta)
        beta_nuevo = inv_raiz_2 * (self.alpha - self.beta)
        self.alpha, self.beta = alpha_nuevo, beta_nuevo

    def probabilidades(self) -> Dict[str, float]:
        """Devuelve {'0': P(medir 0), '1': P(medir 1)} sin colapsar el estado."""
        return {
            "0": round(abs(self.alpha) ** 2, 6),
            "1": round(abs(self.beta) ** 2, 6),
        }

    def medir(self) -> str:
        """Simula una medición real: colapsa el estado a '0' o '1'."""
        p0 = abs(self.alpha) ** 2
        resultado = "0" if random.random() < p0 else "1"
        if resultado == "0":
            self.alpha, self.beta = 1 + 0j, 0 + 0j
        else:
            self.alpha, self.beta = 0 + 0j, 1 + 0j
        return resultado

    def simular_mediciones(self, veces: int = 1000) -> Dict[str, int]:
        """Repite `veces` mediciones estadísticas sin alterar el estado actual."""
        p0 = self.probabilidades()["0"]
        conteo = {"0": 0, "1": 0}
        for _ in range(veces):
            resultado = "0" if random.random() < p0 else "1"
            conteo[resultado] += 1
        return conteo

    def __str__(self) -> str:
        return f"({self.alpha:.3f})|0> + ({self.beta:.3f})|1>"


if __name__ == "__main__":
    print("=== Punto 10: Simulador de un qubit ===\n")

    print("--- Caso 1: X|0> debe dar |1> ---")
    q1 = Qubit(1 + 0j, 0 + 0j)
    q1.aplicar_x()
    print(f"Estado tras X: {q1}  | Probabilidades: {q1.probabilidades()}")

    print("\n--- Caso 2: H|0> debe dar ~50%/50% ---")
    q2 = Qubit(1 + 0j, 0 + 0j)
    q2.aplicar_h()
    print(f"Estado tras H: {q2}  | Probabilidades: {q2.probabilidades()}")
    print(f"1000 mediciones simuladas: {q2.simular_mediciones(1000)}")

    print("\n--- Caso 3: H(H|0>) debe volver a |0> ---")
    q3 = Qubit(1 + 0j, 0 + 0j)
    q3.aplicar_h()
    q3.aplicar_h()
    print(f"Estado tras H dos veces: {q3}  | Probabilidades: {q3.probabilidades()}")
