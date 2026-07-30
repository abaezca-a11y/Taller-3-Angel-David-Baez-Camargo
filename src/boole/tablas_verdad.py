import itertools
from typing import Callable, List, Tuple


def expresion_1(A: bool, B: bool, C: bool, D: bool) -> bool:
    """(A AND B) OR (NOT C)"""
    return (A and B) or (not C)


def expresion_2(A: bool, B: bool, C: bool, D: bool) -> bool:
    """(A XOR B) AND C   -- en Python, A != B equivale al XOR booleano"""
    return (A != B) and C


def expresion_3(A: bool, B: bool, C: bool, D: bool) -> bool:
    """(A OR B) AND (NOT A OR C)"""
    return (A or B) and ((not A) or C)


def generar_tabla(funcion: Callable[[bool, bool, bool, bool], bool]) -> List[Tuple]:
    """Evalúa `funcion` en las 16 combinaciones de A, B, C, D."""
    return [
        (A, B, C, D, funcion(A, B, C, D))
        for A, B, C, D in itertools.product([True, False], repeat=4)
    ]


def imprimir_tabla(funcion: Callable, nombre: str) -> None:
    print(f"\n--- Tabla de verdad: {nombre} ---")
    print(f"{'A':<5}{'B':<5}{'C':<5}{'D':<5}Resultado")
    print("-" * 30)
    for A, B, C, D, resultado in generar_tabla(funcion):
        fila = "".join("1" if v else "0" for v in (A, B, C, D))
        print(f"{fila[0]:<5}{fila[1]:<5}{fila[2]:<5}{fila[3]:<5}{'1' if resultado else '0'}")


if __name__ == "__main__":
    print("=== Punto 7: Tablas de verdad y circuitos lógicos ===")

    imprimir_tabla(expresion_1, "(A ∧ B) ∨ ¬C")
    imprimir_tabla(expresion_2, "(A ⊕ B) ∧ C")
    imprimir_tabla(expresion_3, "(A ∨ B) ∧ (¬A ∨ C)")

    print("\n--- Evaluación puntual (ejemplo de uso directo) ---")
    print(f"expresion_1(True, False, True, False) = {expresion_1(True, False, True, False)}")
    print(f"expresion_2(True, False, True, False) = {expresion_2(True, False, True, False)}")
    print(f"expresion_3(True, False, True, False) = {expresion_3(True, False, True, False)}")
